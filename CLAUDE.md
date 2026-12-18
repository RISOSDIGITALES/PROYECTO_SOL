# PROYECTO SOL — G54 Platform + Crating Express + Nomify

## REGLA ABSOLUTA — G54 Platform

> **NADA específico de ningún cliente puede estar hardcodeado en los agentes de G54.**
> Los workflows de G54 (`workflow-strategist-ai-g54-v3.json`, `workflow-ideas-ai-g54.json`, `workflow-rrss-n8n-v13.json` (Content AI), `workflow-distribution-ai-g54.json`, `workflow-community-ai-g54.json`, `workflow-sales-ai-motor-g54.json`, `workflow-analytics-ai-g54.json`, `workflow-analytics-v3-meta-reporte.json`, `workflow-image-generator-g54.json`) son de la **plataforma**, no de CE.
> Cualquier restricción, prompt, configuración o dato de un cliente específico (incluyendo CE) va en:
> - El perfil de empresa en G54 API (`/api/n8n/companies/{id}`)
> - Airtable del cliente (solo para workflows CE-específicos)
> - El nodo ⚙️ Config del workflow con `continueOnFail` leyendo de G54
>
> **Workflows exclusivos de CE** (sí pueden tener lógica CE): `workflow-marco-ce.json` (Alex/Marco, ID `zAhV8gEsXD8dCrXq`) y sus subworkflows (01-06, Voice Agent, Telegram), `workflow-rrss-automation-ce.json` (puente legacy pre-G54)
>
> **Corrección 2026-07-24 (ítem 170):** `workflow-rrss-n8n-v13.json` (Content AI) estaba mal listado acá como "exclusivo de CE" desde el origen de este archivo — quedó desactualizado desde que se hizo multiempresa el 02-jul (ítem 79). Confirmado hoy con una auditoría completa que sí es 100% plataforma — corregido en esta regla. `workflow-analytics-ai-mensual-g54.json` (el ID viejo `BrH8GNURlqynJK1H`) quedó retirado el mismo día — nunca se había hecho multiempresa, tenía un token real de Facebook hardcodeado, y su función ya la cumple `workflow-analytics-v3-meta-reporte.json`.

## REGLA ABSOLUTA — Sincronización con GitHub

> **Todo commit hecho en una sesión debe empujarse a `origin/master` (GitHub, `RISOSDIGITALES/PROYECTO_SOL`) antes de cerrar esa sesión — sin necesidad de pedirlo cada vez.**
> La usuaria trabaja desde dos computadoras distintas (oficina y casa), cada una con su propio Claude Code corriendo en local. Si los commits se quedan solo en el disco de una máquina, la otra máquina jamás los ve — este archivo (CLAUDE.md) y todo el código quedan desincronizados entre las dos, y una sesión nueva en la otra computadora "no encuentra nada" aunque el trabajo ya se haya hecho.
> **Instrucción permanente, autorizada por la usuaria el 2026-08-21:** al final de cada sesión (o en cualquier punto natural de cierre), correr `git push` sobre la rama activa si hay commits locales por delante del remoto — sin preguntar primero, esto ya cuenta como autorización de antemano. Antes de cada sesión nueva, correr `git pull` (o `git fetch` + revisar si hay commits nuevos del remoto) para no trabajar sobre una copia vieja.
> Esto no cubre otras acciones de git de mayor riesgo (force-push, rebase, reset --hard, etc.) — esas siguen requiriendo confirmación explícita como cualquier operación destructiva.

## REGLA ABSOLUTA — Nunca secretos reales en un commit (hook automático desde 2026-09-17)

> **Instalado tras un incidente real, no como medida preventiva teórica:** el token del bot de Telegram de Marco quedó expuesto en texto plano en 11 commits distintos del historial público de GitHub durante casi 2 meses (27-jul a 17-sep) — y se confirmó que alguien lo explotó de verdad, mandando spam directo a un chat real sin pasar por nuestra infraestructura (ver ítem 346). Redactar secretos "a mano" antes de sincronizar cada workflow ya falló 11 veces seguidas con este mismo secreto — no alcanza como única defensa.
> **Hook `.githooks/pre-commit`** (versionado en el repo, no en `.git/hooks/` que no viaja entre clones) bloquea cualquier commit que contenga un secreto real con formato reconocible: token de bot de Telegram, keys de Groq/Gemini/OpenRouter, tokens de Facebook, tokens personales de GitHub. No reemplaza la disciplina de redactar — es la red de seguridad para cuando esa disciplina falla.
> **En una máquina nueva o un clon fresco del repo, el hook NO se activa solo** — correr una sola vez: `git config core.hooksPath .githooks`. Sin ese paso, el archivo existe en el repo pero git sigue mirando `.git/hooks/` y lo ignora.
> **Actualizado 2026-09-28:** el `G54_AGENT_TOKEN` dejó de ser una excepción. Este repo es público, así que ningún secreto real vive en archivos versionados: el token de la API de n8n, el de Netlify, la key de VAPI, el `G54_AGENT_TOKEN` y la contraseña maestra de G54 están en **`.secrets.local.md`** (raíz del repo, en `.gitignore`, formato `NOMBRE=valor`). El hook también lee ese archivo y bloquea cualquier commit que contenga alguno de esos valores.

## Pruebas pendientes (lista viva, actualizada el 2026-11-21)

Las ya confirmadas se sacan de acá (las del 14-dic quedaron en `PROYECTO-SOL/historial/claude-md-movido-2026-12-14.md`). Cambios ya hechos y probados por partes (código de producción con entradas simuladas o flujos temporales), que todavía no se confirmaron con un caso real de punta a punta. Al confirmar uno, sacarlo de acá y anotarlo en el ítem del changelog que corresponda.

3. **"Ejecutar seguimiento IA" enviado de verdad** (ítems 397 y 406): solo se probó con números inventados y con la ruta de Telegram en local. Telegram confirmado el 05-oct (la usuaria apretó el botón en su trato 210 y le llegó el mensaje; ejecución 19:27 UTC sin errores). Falta: por WhatsApp, escribirle a Marco desde un número real y, antes de 24h, apretar el botón. Probar también dos clics seguidos (el segundo no manda). Ojo: G54 responde `ok:true` aunque no se envíe.
5. ~~Logo en los correos de Camila~~: cargado el 26-oct (ítem 461); correo real enviado el 11-nov a anget3747@gmail.com (ítem 558), falta que la usuaria confirme cómo se ve.
8. **Primer Reel real** (ítems 456, 458 y 559): probado el 11-nov con un video de prueba en el pedido 2 (post 214, borrador). Reels AI escribe bien el texto, pero G54 no le avisa: falta registrar la clave `rrss_reel` en `/api/agent-endpoints` (apuntando a `reel-subido-g54`). G54 sí manda `pedido_id`. La clave no está en el catálogo de G54 (422 al registrarla): pedido al ingeniero en el Éxodo (11-nov). Revisado el 2-dic: sigue sin estar en el catálogo (24 claves, 23 registradas). Después, repetir con un video real en el pedido 1.
6. **Botón "Ejecutar" de Prospección (paso 7):** el flujo `jg5SENgRpe2wLBTn` quedó rehecho y activo el 28-oct (ítem 474), con Foursquare y Tavily en vez de Google. Corrida real confirmada el 28-oct (tratos 226 y 227 de Crating Express). El 6-nov (ítem 528) Hunter se consultó en una corrida real y respondió bien, pero no tenía correo para ese dominio. Falta ver un correo encontrado por Hunter: va a salir solo en las corridas reales (Hunter cobra solo cuando encuentra).
7. ~~**Llamada real a Marco por teléfono (VAPI)**~~ — confirmada el 04-nov: una llamada transferida desde Bubble llegó al +1 786 y Marco contestó con `groq / llama-3.3-70b-versatile` ("Gracias por llamar a Creating Express. Soy Marco…", 43 s, US$0,085). Detalles vistos: la voz dice "Creating/Krating Express" y se despidió en inglés aunque le hablaron en español. **Despedida corregida el 11-nov (ítem 564): falta una llamada real en español para ver que se despida en español y corte.** **17-dic: sigue con `gpt-4.1-mini`, que se apaga el 14-ene (ítem 851). El día que la usuaria pueda llamar (a más tardar, primera semana de enero): pasar VAPI a `gpt-6-luna` y cambiarlo en «🔎 Modelos en uso» del vigía; en simulaciones a veces tardó hasta 3,8 s. En esa llamada, en español, ver que no haga pausas largas, que no repita preguntas, que corte sola al despedirse (las simulaciones no probaron esa función; OpenAI la limita con razonamiento y VAPI no aclara cómo lo resuelve: si falla, poner `reasoningEffort: none`), que al final dé el número de WhatsApp para que escriba el cliente (no debe prometer ni mandar ningún mensaje, ítem 821), y mirar el costo en VAPI. La usuaria la dejó para después (15-dic).**

9. **Respuesta manual de WhatsApp desde el panel de G54** (ítem 590): probada de punta a punta con un contacto inventado (G54 la marcó enviado). Falta una real: que alguien escriba al WhatsApp de Crating Express y, antes de 24 h, responderle desde el panel; ver que le llegue y que Marco no conteste encima.

10. **Foto real a Marco por WhatsApp, otra vez** (ítem 597): la imagen ahora viaja embebida al modelo de visión. Mandar una foto al WhatsApp de Crating Express y ver que Marco la describa.

11. **Marco: descuento con 2+ unidades en una conversación real** (ítems 649 a 651, 658 y 659): tipo de caja, cantidad y pregunta del correo ya probados de punta a punta en una copia sin envíos. El aviso de descuento va a cratingexpress01@gmail.com y la usuaria no quiere correos de prueba ahí: confirmarlo con el primer cliente real que pida 2 unidades o más.

14. **Marco pregunta «¿cómo nos conociste?»** (ítem 740): ver en el primer cliente real que acepte la cotización que la respuesta quede en la nota del trato del CRM.

13. **Aviso de pedido web y saludo de Marco como asistente virtual** (ítem 733): ver que el próximo pedido real de la web llegue a cratingexpress01 y que Marco salude como «asistente virtual» en la próxima conversación o llamada real.

12. **Mónica: un video adjunto** (ítem 686): el lector transcribe su audio con OpenAI (Groq de respaldo, ítem 710), pero no se pudo probar (sin ffmpeg para armar un video). Confirmarlo con el primer video real, cuando el ingeniero la encienda.

## Próxima sesión — por dónde seguir (actualizado el 2026-11-24)

**Cómo trabajar (pedido de la usuaria, 23-oct):** de a poco, un paso por vez, de lo más chico a lo más grande, enumerando qué se hace y reportando el % de uso (`mcp__ccd_session_mgmt__get_usage`) al terminar cada paso. Si el uso semanal pasa el 90 %, parar y avisar.

**Rutina diaria (al saludo de la usuaria; escrita el 23-nov):** (1) `git pull` y uso (`get_usage`). (2) `python PROYECTO-SOL/scripts/diag-rutina.py <desde>` (flujos, errores, cola de posts, panel, docs y firma de Meta); si algo corrió raro, ver el modo de sus ejecuciones. (3) **Comentarios de Don Marc en Notion** (pedido del 23-nov): página RESUMEN DIARIO (`30df43e6-295a-8099-b893-fff221c1dfa1`), leer con `notion-fetch` solo la entrada del día anterior: sus comentarios son las negritas dentro del texto, más las propiedades «Comnts Mc» y «VB Mc». Pasar a pendientes lo que pida o pregunte. (4) Anotar el corte de día en el changelog, archivar lo de más de 2 días, actualizar «Próxima sesión» y subir.

**Para gastar menos uso (revisado el 30-oct):** este archivo se carga entero en cada sesión y en cada mensaje, así que su tamaño es lo que más pesa. (1) Aquí quedan solo los ítems del changelog de los últimos 2 días; los demás van a `PROYECTO-SOL/historial/changelog-N-....md`. (2) Cada ítem nuevo, en 5 líneas o menos: qué se hizo, por qué y qué falta; el detalle técnico va en el mensaje del commit. (3) Solo los últimos 3 reportes diarios. (4) La referencia que casi no se usa va en su propio archivo con un puntero (por ejemplo, `PROYECTO-SOL/nomify/planilla-nicaragua.md`). (5) En Bubble, su CLAUDE.md guarda solo los últimos 10 ítems; el resto, en `docs/changelog-historico.md`. (6) Una sesión larga encarece cada mensaje: un tema grande y distinto (por ejemplo, el diseño de una mascota) va en su propia sesión. (7) Capturas de pantalla chicas (zoom o escala 0,5), sin repetirlas, y los ajustes de diseño pedidos juntos en un solo mensaje cuando se pueda.

**Para la próxima sesión (actualizado el 18-dic):**

*Para hacer ya:*
000. ~~**Grillo — ordenar tareas (0.2.4)**~~ — valió el 18-dic con el modelo bueno (ítem 858). Habilidad lista; si se toca, repetir con `4-probar-ordenar-tareas.ps1`.
0a. **Posts que garantizan la entrega el mismo día** (ítem 830, revisado el 17-dic leyendo las dos redes): el 227 está en **Instagram** (4-dic), no en Facebook; hay unas 20 publicaciones parecidas desde el 24-sep (12 en Facebook, 8 en Instagram). Los datos dicen que depende del volumen y la hora de confirmación. **224 (Facebook, 1-dic): frase cambiada el 17-dic** con el sí de la usuaria (foto, fecha y resto del texto iguales; copia en `respaldos-locales/fb-post-224-antes-2026-12-17.json`; en G54 queda el texto viejo). **Falta el 227:** lo edita la usuaria en la app de Instagram, cambiando esa oración por: «Our certified wood meets international export standards, and same-day delivery is available from our Doral / Miami, Florida workshop, depending on order volume and when you confirm.» Las demás, viejas, se dejan. El hueco del control de Content AI se corrigió (ítem 843).
00. **Modelos de OpenAI que se apagan:** cambiados en n8n y Bubble (ítems 848 y 850; Bubble, sus ítems 631 y 632). **Falta la voz de Marco, antes del 14-ene** (prueba pendiente 7). **21-dic (lunes), en la rutina:** ver que corrió bien el vigía de modelos de IA (`DMQYuhLY09EZfoE4`, ítems 815 y 847); tiene que avisar solo de la voz de Marco (`gpt-4.1-mini`, 14-ene). Los flujos son 43 (39 activos).
0. **Habilidad de ordenar tareas para Don Marc** (entrada del 12-dic, ítem 808): él va a pedir ayuda para implementarla; armarla con sus propias tareas cuando la pida (sin tocar el Grillo de la usuaria). Lo de si «aprende para mejorar» ya se le respondió (14-dic). Ojo: `3-actualizar-grillo.ps1` copia con `-Force` y pisaría lo que el Grillo aprenda en `skills\mda`.
1b. **7 borradores de Camila (Miami Art Week, ids 32-38, ítem 718):** son pruebas (la usuaria, 10-dic): no hay que avisar ni aprobarlos. **Trato 288** (pedido real por la web del 24-nov, ítem 714): que el vendedor confirme tipo de caja y fecha.
2. **Paquete de Mónica v15:** está en git, en `docs/monica-v15/` de `DESARROLLO_SOL` (decidido el 23-nov: el ingeniero lo toma de ahí; copia en `C:\SOLANGE RESPALDOS\agente-correo-monica-SOL\v15-SOL\para-el-ingeniero\`).
4b. **Inventario:** la página de Notion está en la papelera (ítem 817); la pregunta a Don Marc (¿lo paso a la sección nueva de Paperclip?) no salió en el reporte publicado del 15-dic, así que él no la vio (ítem 833); la usuaria decide si la hace.
4e. **Mónica con el tono y la firma de Lea Sandoval** (ítem 738): probada en real y subida a `DESARROLLO_SOL` (último: `53de6f9`, con los resaltados del ítem 743 probados en real); **2-dic: el ingeniero ya lo subió** (según la usuaria); falta que Don Marc lo pruebe.
4d. **Personajes de G54 (Don Marc, 28-nov, sin prioridad; 30-nov: primero la estrategia de marketing, un avatar o varios, la define Don Marc con la usuaria):** proponer qué personajes necesita G54 (vendedor, explicador de la plataforma, uno por servicio) y cómo definir nombre, aspecto y ropa de cada uno. **1-dic:** la usuaria subió a Notion la propuesta de la familia de avatares (`Growth54_Sistema_de_Agentes_Completo.pdf`).
4g. **Reunión con Don Marc** (solo cuando él la convoque; no proponerla)  sobre los papeles de Marco, Mónica, Lea y el Carpinterito en CE** (1-dic; 2-dic: «vamos a pulir esto también», ahí revisa también las notas de avatares): la agenda él; preparación hecha el 2-dic (en el chat). El Carpinterito es el avatar animado inicial de Marco (antes Alex). Notas a la propuesta de avatares para la reunión: https://claude.ai/artifact/NWP86zLcxkN4Bk2EiDhUXA

4i. **Bubble 54 (ítem 795):** los 13 menores de `docs/revision-2026-11-28.md` quedaron hechos el 10-dic (revisión completa). Cuando el ingeniero suba la versión, correr `python -m app.migrations` (0010-0013).

4j. **Análisis de plataformas y proyectos para Don Marc (10-dic, ítem 797):** https://claude.ai/artifact/Jy45U7RvDU3GwQREqjq6Tm (documento editable; reemplaza al del 9-dic, que no quedó publicado). Actualizado el 10-dic (Bubble, inglés del sitio y TikTok hechos). Falta que Don Marc lo lea. La propuesta de medir clientes por canal se sacó el 10-dic: no fue pedida. **Versión final con los cambios de la usuaria (10-dic):** copia en `PROYECTO-SOL/documentos/2026-12-10-analisis-plataformas-y-proyectos.md`. **En el reporte del 10-dic, ponerlo como respuesta a Don Marc («¿dónde puedo verlo?», entrada del 9-dic): el enlace y la tabla tal cual, sin agregar nada.**

Lo ya hecho o descartado de esta lista (y el detalle del sitio de CE, dado por terminado el 9-dic) se movió el 14-dic a `PROYECTO-SOL/historial/claude-md-movido-2026-12-14.md`.

*Esperando un dato de la usuaria:*
5. **Inventario de tareas repetitivas y preguntas de la Base de Conocimiento (pedido de Don Marc, 25-nov):** va primero; completar el borrador `PROYECTO-SOL/documentos/2026-11-24-inventario-tareas-recurrentes.md` (frecuencia, horas al mes, reglas, costo de un error) y responder las preguntas del final de la Base de Conocimiento (Automatización MDA). Lo **oficial** de Hermes (perfil `mda`) espera a que ese proyecto esté aprobado. **27-nov: pasado a la Base de Conocimiento** (decisión de la usuaria, pedido de Don Marc): sección «1b» de la página de Notion «Base de Conocimiento: Sol» (`41ef43e6-295a-80c2-a2a7-eb5d2f102132`), con las 21 tareas y las 5 respuestas propuestas, a la espera de que Don Marc lo revise y se lo dé a Claude (ítem 730). Lo de la llave de Hermes (`PROYECTO-SOL/hermes/1-instalar-llave.ps1`) sigue en espera. **3-dic:** Hermes instalado en esta PC para un perfil de prueba propio (`prueba-mda`, ítem 752); el oficial del servidor sigue esperando. **4-dic:** la usuaria hace hoy pruebas de texto con Grillo. Don Marc va a evaluar otra plataforma de automatización para MDA que usa agentes como Hermes: seguir con Hermes es lo indicado; falta que diga cuál es. Lo de si Grillo fue idea propia ya se le respondió (9-dic). **5-dic:** pasar los 3 archivos corregidos al Grillo de la usuaria (`AppData\Local\hermes`) (prueba de borrado repetida bien el 5-dic, ítem 760). Las 2 habilidades de MDA ya están en su Grillo y probadas (ítem 761); cada cambio en `hermes/` se pasa corriendo `hermes/3-actualizar-grillo.ps1` desde su PowerShell. **11-dic: Paperclip** (plataforma que coordina agentes con tareas, revisores y tope de gasto; Don Marc la propone para MDA en paralelo a Hermes): tiene un conector oficial de Hermes (`hermes_local`, misma máquina), así que Hermes iría como empleado adentro. Se verá sobre la marcha según lo que diga Don Marc; las reglas de trabajo, solo en Hermes.
6. **Avatar de Bubble:** Don Marc eligió la gorra (20-nov). Generar los personajes de nuevo (no editar imágenes) viendo la tendencia de agentes que mandó Don Marc: página «Tendencia de Avatares;» en Notion (`41ff43e6-295a-8053-8e24-cb6433565df3`, dentro de Bubble54 › BUBBLE para G54 › Bubble): el muñeco de peluche de MUSE, el agente de Meta, y cómo lo visten las marcas (Spotify, oficina, granjero). Detalle en el ítem 619 del CLAUDE.md de Bubble. **Don Marc, 26-nov:** nada muy elaborado todavía; bocetos para presentar la idea, y el detalle cuando se elija uno. **Don Marc, 27-nov: le gustan más los androides** (que se note que es una IA; se usarán seguido en marketing). **2-dic (según la usuaria): ahora prefiere personajes humanos**, no androides. Boceto en `opciones-personajes-27nov.jpg` (Notion, entrada del 27-nov). **10-dic (Don Marc):** «a un paso de la definición», espera que el ingeniero muestre el menú con los cambios del sitio.
8. **Cotizador versión S: revisada por la usuaria y pasada completa a `DESARROLLO_SOL` el 23-nov** (merge `6d8083c`, ítem 707). **26-nov: ya parece estar en producción** (`/ayuda` y `/crm` pasaron de 404 a pedir login; `origin/master` del cotizador tiene el merge, ítem 726). `/branding/logo` sigue en 404: falta subir el logo en producción. Falta confirmar entrando al sistema que las 7 migraciones corrieron. Después, revisar en producción los «Contacto principal» creados con el nombre de la empresa, y Don Marc confirma el precio en vivo. **Probarlo en producción no nos corresponde** (la usuaria, 3-dic): lo revisan el ingeniero y Don Marc.

*Recordar a la usuaria:*

*Inventario de tareas RISOS (hoja editable de la usuaria, 26-nov):* https://claude.ai/artifact/K17GtkuUTi6vmUSuTPTeCW (se lee con el conector de Claude Docs, hoja «Inventario»)

*Simulación del sitio de CE (5-dic, ítem 766):* https://claude.ai/artifact/44WwydED1EhbzJtvRZ7DU1 — 38 hallazgos; Don Marc pidió (5-dic) resolver lo posible (punto 4h).

*Éxodo vigente (enlace fijo, volver a publicar en este mismo enlace con cada cambio):* https://claude.ai/artifact/PCmGqdkWUMXEFXqvNCUjTr

*Lista para tachar de las tareas del ingeniero:* https://claude.ai/artifact/7SCtd5Eqqubm8CX5PA2unS

*Lista para tachar de las pruebas del cotizador versión S (23-nov):* https://claude.ai/artifact/5aPSrmtT4NeV7iuHXFZjLg (sus marcas y notas se leen con `ArtifactData` `list`, colección `pruebas`)

**De la usuaria (no se pueden hacer desde acá):** probar "Probar mi agente" con el agente de voz encendido (lo hace ella); permisos de estadísticas de LinkedIn.

**Del ingeniero:** los 18 pedidos del Éxodo (entre ellos `rrss_reel` y el `{{nombre}}` de los correos), más el error de «Conectar con Meta» que borró la página de CE (ítem 680) y borrar las conversaciones «PRUEBA SOL» de la memoria de su app (5-nov: 4 resueltos el 4-nov y probados en vivo) (el 5-nov, tras la reunión con el ingeniero, el cotizador y lo legal pasaron a `g54/exodo/tarea-adicional-*.html`; revisado el 27-oct contra el panel `index-wpoZAdm_.js`: se sacaron 7 resueltos; el 28-oct se sumaron 6 de Correo y 2 de Backend, ítems 479 y 480) de `PROYECTO-SOL/g54/exodo/exodo-g54-VIGENTE.html`.

## Qué es este proyecto

**Dónde está cada cosa:** `PROYECTO-SOL/INDICE.md` (repo ordenado el 2026-11-03). La copia de todos los agentes de n8n está en `PROYECTO-SOL/agentes-n8n/` (se regenera con `python PROYECTO-SOL/scripts/exportar-agentes.py`); los nombres de archivo `workflow-*.json` que aparecen en este archivo son los de antes del orden.

Tres líneas de trabajo en un mismo repositorio:
1. **G54 Platform** — plataforma de adquisición digital multi-módulo (ver sección G54 abajo)
2. **Crating Express** — cliente piloto de G54 (embalaje de madera a medida, Miami FL)
3. **Nomify** — sistema de planilla para Nicaragua (Express + MariaDB)

---

# G54 — Plataforma de Adquisición Digital

## Arquitectura G54

G54 es una plataforma completa de adquisición digital. Tiene 4 módulos, cada uno con agentes IA especializados en n8n.

```
SOCIAL MEDIA → TRAFFIC → WEBSITE → LEADS → SALES → RETARGETING (SEM)
     ↑              ↑         ↑           ↑
  Módulo 1       Módulo 2   Módulo 4   Módulo 3
```

| Módulo | Nombre | Estado | Agentes IA |
|---|---|---|---|
| **1** | **Social Media (RRSS)** | ✅ v1.4 listo | Strategist ✅ v3.0, Content ✅ v1.4, Distribution ✅ v1.0, Community, Sales, Analytics |
| **2** | **SEO / AEO / GEO** | 🔜 Próximo | SEO Strategist, Content SEO, Technical SEO, Analytics SEO |
| **3** | **SEM (Paid Ads)** | ⏳ Pendiente | Ads Strategist, Ads Creative, Campaign Manager, Ads Analytics |
| **4** | **Web Development** | ⏳ Pendiente | UX/UI, Web Builder, Conversion Optimizer |

**Flujo estratégico:** RRSS genera demanda → SEO captura → Website convierte → SEM acelera → Analytics retroalimenta

## G54 API — Conexión verificada

- **API Base URL:** `https://apigrowth.mdarthurdigital.com` (test/dev activo)
- **Producción:** `https://api.growth54.com` (no activa aún)
- **Auth:** `N8N_API_TOKEN` (read) y `AGENT_API_TOKEN` (write) via Bearer — **en dev mode, tokens vacíos funcionan sin auth**
- **Admin panel:** `https://growth.mdarthurdigital.com/admin`
- **Comprobado en vivo 2026-05-27**: endpoints responden sin tokens

### Endpoints n8n (read — N8N_TOKEN):

| Endpoint | Respuesta |
|---|---|
| `GET /api/n8n/companies/{id}` | Perfil empresa completo |
| `GET /api/n8n/companies/{id}/productos-servicios` | Servicios activos |
| `GET /api/n8n/companies/{id}/rrss/estrategia` | Estrategia RRSS (lo llena el Strategist AI) |
| `GET /api/n8n/companies/{id}/rrss/ideas` | Ideas aprobadas en cola |
| `GET /api/n8n/companies/{id}/rrss/posts` | Posts generados |

### Endpoints agent (write — AGENT_TOKEN):

| Endpoint | Uso |
|---|---|
| `POST /api/agent/rrss/posts` | Guardar post generado |
| `POST /api/agent/rrss/ideas` | Guardar ideas nuevas |
| `POST /api/agent/rrss/estrategia` | Guardar estrategia (Strategist AI) |
| `PUT /api/rrss/ideas/{id}/status` | Actualizar estado idea |
| `PUT /api/rrss/posts/{id}/status` | Actualizar estado post |

### Config node n8n (⚙️ Config Growth54):
```
G54_BASE_URL    = https://apigrowth.mdarthurdigital.com
G54_N8N_TOKEN   = ""  (vacío = dev mode, acepta sin auth)
G54_AGENT_TOKEN = <G54_AGENT_TOKEN — ver .secrets.local.md>
G54_COMPANY_ID  = 1   (Crating Express)
```

### Datos en G54 para Crating Express (company_id=1):
- **Empresa:** nombre, descripción, value_proposition, base_city, website, emails[], phones[]
- **7 productos/servicios** cargados (name, description, keywords[])
- **Email empresa:** cratingexpress01@gmail.com
- **Estrategia:** `null` — la llenará el Strategist AI (agente separado, por construir)
- **Ideas:** `[]` — se agregan desde el panel admin o via Strategist AI

### Patrón de integración (mismo para todos los módulos):
```
⚙️ Config G54 → 🎯 Obtener [Datos Módulo] → 🔧 Preparar Contexto
→ 🤖 Generar contenido (Gemini + Groq fallback)
→ 💾 POST /api/agent/[módulo]/[recurso]
→ Estado updates via PUT /api/[módulo]/[recurso]/{id}/status
```

**Regla clave:** todo lo configurable (prompts, instrucciones, parámetros) viene de la API de G54, no hardcodeado en n8n.

## G54 — Módulo 1: Social Media (RRSS)

**Workflow n8n:** `RRSS Automation — Crating Express v1.3 (G54)` (ID: `wyO1f93A66imn9qw`)
**Archivo:** `workflow-rrss-n8n-v13.json`

### Agentes del módulo — Estado completo:
1. ✅ **Content AI v1.4** — genera posts con framework 8 pasos SEO/AEO/GEO. ID: `wyO1f93A66imn9qw`. Archivo: `workflow-rrss-n8n-v13.json`
2. ✅ **Strategist AI v3.0 (Tendencias)** — construye y guarda la estrategia (ya no genera ideas, ver ítem 120). ID: `S62o0wcXq8Wfj67S`. Archivo: `workflow-strategist-ai-g54-v3.json`
3. ✅ **Ideas AI** — genera las ideas semanales siguiendo la estrategia ya aprobada, keyword→idea forzado con validación de coherencia. Webhook `ideas-ai-g54` + trigger semanal propio (mismo patrón de auto-despacho que el puente de Distribution AI). ID: `nHawWPIIu51ABBgl`. Archivo: `workflow-ideas-ai-g54.json`
4. ✅ **Distribution AI v1.0** — publica FB/IG via Graph API directo. ID: `IRCoya91PKPjpT1T` (el ID original `nmOjyvdfTkEo5FVJ` de la creación quedó desactualizado — el workflow se recreó en algún momento antes del 1-jul, corregido en la tabla el 14-jul). Archivo: `workflow-distribution-ai-g54.json`
5. ✅ **Community AI v1.0** — responde comentarios y DMs de FB/IG. ID: `62tIvF0snsrMj0sM`. Archivo: `workflow-community-ai-g54.json`
6. ✅ **Sales AI / WA Engine Motor (G54)** — agente de chat genérico WA + FB/IG DM. ID: `otycsrxrMEMuxuwD`. Archivo: `workflow-sales-ai-motor-g54.json`
7. ✅ **Analytics AI Semanal** — reporte lunes 8am. ID: `EX9K1AZwKeouSJ9G`. Archivo: `workflow-analytics-ai-g54.json` — **corregido 2026-07-18 (ítem 149):** el ID viejo documentado acá (`ocQAzbiftXXOfjct`) resultó ser el duplicado real, no este — quedó desactivado ese día tras confirmar que `EX9K1AZwKeouSJ9G` es el que de verdad tiene el webhook dual-mode y las ejecuciones reales desde el ítem 85
8. ✅ **Analytics AI Mensual** — reporte día 1 de cada mes (vía webhook bajo demanda, el trigger automático mensual sigue desactivado a propósito, ver ítem 149) + modo "Compartir" bajo demanda. ID: `YI9EfJYcWJN4bbM9`. Archivo: `workflow-analytics-v3-meta-reporte.json` — **corregido 2026-07-24 (ítem 170):** el ID viejo documentado acá (`BrH8GNURlqynJK1H`, "ANALYTICS MENSUAL — Reporte Mensual RRSS") resultó ser un duplicado nunca actualizado a multiempresa — con `G54_COMPANY_ID` fijo en `1`, sin webhook (solo Schedule + trigger manual), y un token real de Facebook hardcodeado en texto plano. Retirado (`[DUPLICADO INACTIVO]`, desactivado, secretos borrados) — su función ya la cumple mejor este ID desde el ítem 148

**Todos activos en n8n** (2026-06-25). Alex CE (`zAhV8gEsXD8dCrXq`, path `whatsapp-ce`) es independiente e intocable.

> **Nota equipo:** G54 y este proyecto son desarrollados por dos personas: el usuario (risosadmi@gmail.com) y Walter (ingeniero). NO hay un equipo externo. El frontend del panel admin de G54 (`growth.mdarthurdigital.com/admin`) no está en ningún repositorio conocido — pendiente confirmar con Walter dónde vive ese código.

### Framework 8 pasos (Content AI v1.3):
1. Intención de búsqueda (informacional/comercial/transaccional/local)
2. Keywords secundarias (3-5)
3. AEO — respuesta directa para búsqueda por IA
4. Hook con keyword principal
5. Desarrollo (datos + prueba social)
6. GEO (Miami, South Florida, Miami-Dade)
7. Adaptación tono redes sociales
8. CTA con URL obligatorio + hashtags

### Estado actual v1.4:
- ✅ Lee empresa y servicios desde G54 API
- ✅ Lee ideas aprobadas desde G54
- ✅ Guarda posts generados en G54
- ✅ Email de aprobación (español únicamente, referencias al parseo ES)
- ✅ Al aprobar → status `aprobado` en G54 → Distribution AI lo recoge
- ✅ Distribution AI publica FB/IG directo via Graph API (sin Make.com)
- ✅ 0 tokens hardcodeados

### Community AI y Sales AI Motor — detalles
Webhooks, tokens, CRM, bugs corregidos y la tabla «Alex vs Sales AI Motor»: en `PROYECTO-SOL/historial/claude-md-movido-2026-12-14.md` (sección Referencia). Regla que sigue vigente: el Motor (`otycsrxrMEMuxuwD`, path `wa-engine-g54`) es genérico; Marco/Alex (`zAhV8gEsXD8dCrXq`, path `whatsapp-ce`) no se toca desde la plataforma.

## G54 — Arquitectura Multi-tenant (2026-06-04)

### Decisión arquitectural
G54 es una plataforma para múltiples clientes simultáneos. La resolución de qué empresa es cuál se hace por **query param en el webhook URL**, no hardcodeado.

**Setup por cliente:**
1. Cliente crea su Meta App en developers.facebook.com
2. Registra webhook apuntando a la URL con su company_id:
   - Community AI: `https://n8n.mdarthurdigital.com/webhook/community-ai-g54?company=N`
   - Sales AI WA: `https://n8n.mdarthurdigital.com/webhook/wa-engine-g54?company=N`
   - Sales AI FB/IG DM: `https://n8n.mdarthurdigital.com/webhook/sales-ai-social?company=N`
3. Cliente genera Page Access Token desde Meta Business Suite y lo sube al panel G54
4. Distribution AI lee el token desde G54 — sin hardcode

**Patrón implementado en workflows:**
```
Webhook (con ?company=N)
→ ⚙️ Config G54 (base URL + tokens + fallback company=1)
→ 🔍 Preparar Resolución (lee query.company + extrae phone_number_id o page_id)
→ 🏢 Resolver Empresa (G54) — GET /api/n8n/wa-phones/{id} o /pages/{id} [continueOnFail]
→ 🏢 Aplicar Config Empresa (merge: query param > API response > fallback CE)
→ resto del flujo con company_id dinámico
```

**Fallback actual:** mientras G54 no implementa los endpoints de resolución, todos usan company_id=1 (CE). El query param ya funciona hoy.

### Endpoints confirmados G54 (2026-06-25)
- ✅ `GET /api/n8n/pages/{page_id}` → `{ company_id, fb_access_token, ig_user_id }` — **EXISTE y responde**. Para CE: `GET /api/n8n/pages/1713965015486703`. Nota: `ig_user_id` devuelve `null` actualmente — pendiente que Walter lo pobla en el panel admin. El IG publishing de CE funciona igual porque el Content AI usa el token directamente.
- **PENDIENTE Walter:** `GET /api/n8n/wa-phones/{phone_number_id}` → para resolver empresa por número WA
- ~~**PENDIENTE Walter:** poblar `ig_user_id`~~ — ya viene lleno (`17841446392201293`, comprobado el 26-nov; el `IG_ACCOUNT_ID` viejo de la sección de variables de n8n es de antes)
- **AGENT_TOKEN confirmado:** `<G54_AGENT_TOKEN — ver .secrets.local.md>` — usar en `G54_AGENT_TOKEN` del Config node

### Meta Tech Provider — Proceso necesario para escalar
Para que G54 maneje FB/IG de múltiples empresas con UNA sola App (en lugar de una App por cliente), se necesita verificación como Tech Provider en Meta:

**Qué resuelve el Tech Provider:**
- Clientes conectan su página a G54 via OAuth ("Conectar con Facebook") — sin crear App propia
- Un solo flujo de autorización cubre: WhatsApp (`whatsapp_business_messaging`), comentarios (`pages_read_engagement`, `instagram_manage_comments`), publicaciones (`pages_manage_posts`, `instagram_content_publish`)
- Tokens se obtienen automáticamente vía Business Login — cliente no toca ningún portal

**Qué se necesita preparar antes de iniciar:**
- Política de privacidad pública de G54
- Demo en video del flujo OAuth completo
- Descripción de caso de uso por cada permiso solicitado

**Tiempo estimado:** 1-3 semanas de revisión por parte de Meta

**Por ahora:** cada cliente crea su propia App (15 min) y usa el query param `?company=N`. Funciona para los primeros clientes mientras se tramita el Tech Provider.

### Dos formas de conectar Meta en el panel G54 — prioridad definida (2026-07-08)

El panel admin de G54 tiene (o tendrá) dos formas de guardar credenciales de FB/IG por empresa:
1. **Configuración manual** (`Conexión de Redes Sociales` → pega token de página + Page ID a mano) — la única forma activa hoy. CE tiene FB e IG configurados así (tokens activos, actualizados 2026-07-07).
2. **Conexión por canal vía OAuth** (`Conectar con Meta`, botón "CONECTAR CON META" en la config de canal FB/IG del embudo) — pensada para cuando G54 tenga la verificación de Tech Provider de Meta (ver sección anterior). Hoy aparece "Sin conectar" para todos los canales, no está en uso.

**Decisión de prioridad (si una empresa llega a tener ambas configuradas):** se busca primero en la configuración de canal por OAuth; si no está conectada, se usa como fallback la configuración manual. Ninguna de las dos es descartable — el fallback existe porque el Tech Provider tomará tiempo en aprobarse y muchos clientes van a seguir en modo manual por un buen tiempo.

**Nota de implementación:** esta prioridad todavía no está codificada en ningún workflow n8n porque el endpoint `GET /api/n8n/pages/{page_id}` de G54 hoy devuelve un solo token, sin distinguir su origen (manual vs OAuth). **Confirmado (2026-07-08):** la próxima actualización de G54 va a exponer ambas fuentes por separado en el endpoint — quedó este punto documentado de antemano para que, cuando eso pase, el nodo `🏢 Aplicar Config Empresa` de cada workflow (Community AI, Distribution AI, Sales AI Motor) implemente el merge con esta prioridad: OAuth primero, manual como fallback.

### Workflows duplicados — nota histórica
- `zAhV8gEsXD8dCrXq` "CE WhatsApp Engine - Sistema de Conversión doble" — DESACTIVADO. Era un duplicado del workflow de Alex que bloqueaba la activación del Sales AI Motor. Alex original sigue intacto.
- Alex CE (`zAhV8gEsXD8dCrXq` nombre correcto: "CE WhatsApp Engine - Sistema de Conversión") usa path `whatsapp-ce` y es independiente de la plataforma G54 genérica. NO tocar.

---

# RRSS Automation — Crating Express

## Archivos

- `workflow-rrss-n8n.json` — Workflow principal: genera posts semanales, crea diseños, envía para aprobación, publica en FB/IG
- `workflow-generador-temas.json` — Workflow auxiliar: genera temas semanales con IA y los guarda en Airtable

## Stack

| Servicio | Uso |
|---|---|
| **n8n** | Orquestador de workflows |
| **Gemini 1.5 Flash** | IA primaria RRSS (gratuita) |
| **Groq `openai/gpt-oss-120b`** | IA primaria de los agentes en n8n (Groq apagó llama-3.3-70b el 16-ago-2026 para cuentas gratis y de desarrollo; confirmado el 14-dic) |
| **Airtable** | Base de datos (empresa, servicios, temas, contenidos, leads, planilla) |
| **Google Drive** | Almacenamiento de imágenes exportadas |
| **Gmail OAuth2** | Emails de aprobación y notificaciones |
| **Facebook Graph API** | Publicación en FB Page |
| **Instagram Graph API** | Publicación en IG (vía FB) |
| **LinkedIn API** | Desactivado (listo para activar) |

## Credenciales n8n requeridas

| Nombre en n8n | Tipo | Estado |
|---|---|---|
| `cuenta de Gmail` / `Gmail account` | Gmail OAuth2 | ✅ Configurado (ID: TESHSjzjMCpCxBBk) |
| `Cuenta de Google Drive` | Google Drive OAuth2 | ✅ Configurado (ID: 5UKwJtdnQeutQ6mg) |
| Groq (WhatsApp/Voz) | API Key | ✅ Actualizada 2026-05-05 (ID: `jORffbRhRNohHT1B`) — ver credencial en n8n |
| ~~DeepSeek (fallback WA)~~ | API Key | ❌ Fuera de uso — confirmado 2026-07-15 que ningún workflow activo lo referencia ya (reemplazado por Gemini como fallback de Groq, ver ítem 104). Credencial vieja sin usar (ID: `YSdODZVNFGSB3Ih9`) |

## Variables n8n requeridas (`$vars`)

| Variable | Descripción |
|---|---|
| `GEMINI_API_KEY` | Google AI Studio — IA primaria RRSS |
| `GROQ_API_KEY` | Groq — IA fallback RRSS / primaria WhatsApp |
| `AIRTABLE_TOKEN` | Token personal de Airtable |
| `FB_PAGE_ID` | `1713965015486703` |
| `FB_ACCESS_TOKEN` | Token larga duración Facebook |
| `IG_ACCOUNT_ID` | `17841402206774619` |
| `IG_ACCESS_TOKEN` | Mismo que FB_ACCESS_TOKEN |
| `EMAIL_APROBACION` | `risosadmi@gmail.com` |

## IDs Airtable

- **Base CE Central Hub:** `appUOYi54iBfaDcLn`
- **Perfil Empresa:** `tblkmBqXrpmGcTNUM`
- **Servicios:** `tbl2mwlJ149CLlMcd`
- **Temas Semanales:** `tblgrYurnqCg8uKtG`
- **Contenidos:** `tbl3ThftAg1Q36roD`
- **WhatsApp_Leads:** `tblGQXzr1zL1T57lS`
- **WhatsApp_Config:** `tblj4radGXHN7HBJi` ← nueva tabla (ver sección abajo)
- **PRODUCTOS Y SERVICIO:** tabla de catálogo de productos CE

## Flujo principal (`workflow-rrss-n8n.json`)

```
Trigger (Lunes 9am)
  → Obtener Empresa + Servicios + Tema pendiente de Airtable
  → Preparar Contexto (nodo Code)
  → Generar Post ES con Gemini  →  fallback Groq si falla
  → Parsear Post ES
  → Generar Versiones EN (FB/IG/LinkedIn) con Gemini  →  fallback Groq
  → Parsear Versiones EN
  → Crear registro en Airtable (estado: Revisión)
  → Tema → "En Proceso" en Airtable
  → Obtener PLANTILLA 1 de Drive
  → Construir URL Imagen
  → Actualizar URLs en Airtable
  → Email de Aprobación (con botones Aprobar/Rechazar)
  → Marcar email enviado
  → PAUSA — espera webhook de aprobación
  → Si Aprobado → Publicar FB + IG → Estado "Publicado" → Tema "Completado"
  → Si Rechazado → Estado "Pendiente" (para edición manual)
```

## Flujo generador de temas (`workflow-generador-temas.json`)

```
Trigger Manual o Domingo 8am
  → Obtener Empresa + Servicios + Temas existentes de Airtable
  → Preparar Contexto (calcula cuántos temas faltan para llegar a 6 pendientes)
  → Si necesita más temas:
      → Generar con Gemini  →  fallback Groq
      → Parsear temas (genera N items, uno por tema)
      → Guardar cada tema en Airtable (estado: Pendiente)
      → Email de notificación por cada tema creado
  → Si ya hay ≥6 pendientes → Email "ya hay suficientes"
```

## Canva (opcional / en pausa)

- Template ID: `DAHD9ElXhl0`
- Campos: `titulo_post`, `descripcion_post`
- OAuth2: Client ID `OC-AZ0BiE2LEhaf`
- Drive Folder: `10A-FlyJeHtO6Fi50o3uzabr9LseqIH1f`
- El workflow actual usa Drive directamente (sin Canva activo)

## Decisiones de diseño importantes

- **Gemini primario + Groq fallback**: patrón `continueOnFail: true` en Gemini → nodo IF verifica `candidates?.length > 0` → si falla, va a Groq
- **Parseo robusto**: los nodos Code de parseo soportan respuesta de Gemini (`candidates[0].content.parts[0].text`) Y de Groq/OpenAI (`choices[0].message.content`)
- **LinkedIn desactivado**: nodo `post-linkedin` tiene `"disabled": true` — se puede activar sin cambios de lógica añadiendo `LI_ACCESS_TOKEN` y `LI_COMPANY_ID` como variables

### LinkedIn App — Crating Express
- **App name:** Crating Express - La empresa de embalaje de Miami
- **Client ID:** `<LINKEDIN_CLIENT_ID — ver .secrets.local.md>`
- **Client Secret:** guardado en LinkedIn Developer Portal (Autenticación → Secreto principal del cliente) — NO commitear
- **Token anterior encontrado:** formato no estándar — puede ser token viejo o de prueba — NO commitear
- **OAuth callback configurado:** `https://n8n.mdarthurdigital.com/rest/oauth2-credential/callback`
- **Duración token:** 2 meses (5184000 segundos)
- **Creada:** 30 de marzo de 2026
- **Para obtener Access Token:** LinkedIn Developer Portal → app CE → pestaña Autenticación → generar token con OAuth 2.0, o usar la credencial OAuth2 en n8n (ya tiene el callback configurado)
- **Aprobación por email**: usa `$execution.resumeUrl` de n8n + nodo Wait con webhook para flujo pausado

## n8n — Acceso

- **URL:** https://n8n.mdarthurdigital.com
- **API Token:** <N8N_API_TOKEN — ver .secrets.local.md>

Para listar workflows: `GET /api/v1/workflows` con header `X-N8N-API-KEY: <token>`

**n8n-mcp (instalado el 3-dic, ítem 746):** consulta la documentación de cada nodo y valida un flujo completo (`validate_workflow`) antes de subirlo. Va **sin clave de n8n**, así que solo trae 7 herramientas de consulta y no puede tocar nada en n8n; telemetría apagada. Validar antes de cada PUT grande. **En la otra computadora**, correr una vez: `npx -y n8n-mcp@2.101.4 telemetry disable` y `claude mcp add --scope user n8n-mcp -e MCP_MODE=stdio -e N8N_MCP_TELEMETRY_DISABLED=true -e LOG_LEVEL=error -- npx -y n8n-mcp@2.101.4`. Ahí también va el ahorro de uso (`claude-lean-slim`): en `~/.claude/settings.json`, bloque `env` con `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false`, `CLAUDE_CODE_ENABLE_AWAY_SUMMARY=0`, `CLAUDE_CODE_DISABLE_TERMINAL_TITLE=1`, `CLAUDE_CODE_DISABLE_AGENT_PROGRESS_SUMMARIES=1`, `CLAUDE_CODE_GOAL_CHECKIN_MINUTES=0`. Desde el 16-dic, también `MCP_TIMEOUT=120000` (ítem 838).

**Nota importante:** Usar siempre `X-N8N-API-KEY` como header (NO `Authorization: Bearer`). Si el PUT retorna 401 con GET funcionando, es porque el token anterior fue invalidado — generar uno nuevo en Settings → API.

## WhatsApp — Crating Express (Marco)

> **Nombre del bot:** Marco (renombrado de Alex en 2026-06-19). VAPI también usa MARCO.

- **Número:** +1 786-788-0417 (Twilio, registrado en Meta WhatsApp Cloud API)
- **Phone Number ID:** `1083260611538246`
- **WABA ID:** `1449711680212677`
- **Display Name:** Crating Express (aprobado)
- **Workflow principal:** `CE WhatsApp Engine — Marco` (ID: `zAhV8gEsXD8dCrXq`)
- **Webhook path:** `/whatsapp-ce`
- **Cotizador app:** https://cratingcotiza.mdarthurdigital.com/cotizar-caja
- **Cotizador API:** `POST https://cratingcotiza.mdarthurdigital.com/api/cotizar` — integrada ✅
- **Airtable tabla leads:** `WhatsApp_Leads` en base `appUOYi54iBfaDcLn`

### Subflujos de Marco
IDs de los subflujos 01-05, los nodos que reemplazaron al 04 Cotizador (`💰 API Cotizador`, `📝 Armar Mensaje Final`; `🔀 ¿Lead Caliente?` lee de este último) y los flujos viejos sin usar: en `PROYECTO-SOL/historial/claude-md-movido-2026-12-14.md`.

### Flujo actual del bot
```
Webhook → Extraer Mensaje → ⏱️ Esperar anti-race
  → ▶️ 02 Contexto y Lead → ▶️ 01 Clasificador → ▶️ 03 Generador IA
  → 💰 API Cotizador (si todosRecolectados=true)
  → 📝 Armar Mensaje Final (agrega precio al mensaje o lo pasa tal cual)
  → 📤 Enviar Mensaje WhatsApp
  → ▶️ 05 Guardar Lead
  → 🔀 ¿Lead Caliente? (lee clasificacion de 📝 Armar Mensaje Final)
      ✅ Sí → 📧 Notificar Vendedor
```

### State machine — calcProximoPaso (01 Clasificador) ⚠️ SAGRADO — NO CAMBIAR EL ORDEN
```
POST_COTIZACION       → si cotizacion_enviada=true en Notas
PRIMER_CONTACTO       → lead nuevo sin nombre
PEDIR_NOMBRE          → lead existente sin nombre
IDENTIFICAR_NECESIDAD → sin tipo_flujo
FLUJO_CONSULTA        → tipo_flujo='consulta'
PEDIR_PRODUCTO        → sin producto
PEDIR_MEDIDAS         → sin medidas
PEDIR_CORREO          → sin correo_contacto   ← correo SIEMPRE después de medidas
PEDIR_TIPO_CAJON      → sin tipo_cajon
PEDIR_PROTECCION      → proteccion_extra=null
PEDIR_FECHA           → sin fecha
LISTO_PARA_COTIZAR    → todos los datos presentes
```

### Datos recolectados (en Notas JSON de Airtable)
```json
{
  "tipo_cajon": "cajones_cerrados",
  "proteccion_extra": false,
  "correo_contacto": "cliente@email.com",
  "nombre_cliente": "Nombre",
  "fecha": "el viernes",
  "tipo_flujo": "cotizacion",
  "cotizacion_enviada": true
}
```
`cotizacion_enviada: true` se setea en 05 Guardar Lead cuando el cotizador corrió exitosamente. Es la bandera que activa POST_COTIZACION en la siguiente vuelta.

### Clasificación de leads (03 Parsear)
- `clasificacion = 'Caliente'` **SOLO** cuando cliente acepta cotización formal en POST_COTIZACION (regex sobre texto del cliente)
- `nuevoEstado = 'Vendedor notificado'` → dispara email
- `nuevoEstado = 'Calificado'` → cuando todosRecolectados pero aún no aceptó
- `nuevoEstado = 'En calificación'` → en proceso

### Correo al vendedor
- Lee emails de `WA_Email_Vendedor` en PERFIL DE EMPRESA (`tblkmBqXrpmGcTNUM`), separados por `\n`
- Fallback: `risosadmi@gmail.com`
- Formato HTML con tabla estructurada (header rojo, datos del lead)
- Se envía cuando `clasificacion = 'Caliente'` vía nodo `📧 Notificar Vendedor` en workflow principal

### Comportamiento de Marco (IA)
- **Nombre:** Marco (NO Alex — todo en n8n, VAPI y Airtable dice Marco)
- **Idioma:** detecta ES/EN del historial + mensaje actual, responde en el mismo
- **Tono:** directo, coloquial, Miami — NUNCA "Genial", "Excelente elección", "Un placer"
- **Confirmaciones:** varía entre "Listo.", "Anotado.", "Ok.", "Entendido.", "Perfecto." — nunca repite la misma dos veces seguidas
- **Saludo con hora Miami (UTC-4):** buenos días 6-11, buenas tardes 12-18, buenas noches 19-5
- **Primer mensaje:** SIEMPRE se presenta — "Buenos días, soy Marco de Crating Express."
- **Preguntas off-script:** responde en 1 oración y continúa con el dato pendiente
- **NUNCA pregunta:** recogida, entrega, dirección, método de envío, logística
- **Fecha:** si el cliente la menciona en el primer mensaje, el fallback regex en 03 Parsear la extrae aunque el AI no la ponga en el JSON
- **Cotizador:** llama a `POST /api/cotizar` cuando todos los datos están listos; el precio aparece DENTRO del chat de WA con disclaimer de estimado
- **Post-cotización:** pregunta si quiere cotización formal por correo → si acepta → confirma y cierra; si se despide → "¡Hasta luego! 👋"
- Medidas SIEMPRE en pulgadas — NUNCA centímetros

### Cotizador API
- **Endpoint:** `POST https://cratingcotiza.mdarthurdigital.com/api/cotizar`
- **Body:** `{ "tipo_caja": "cajones_cerrados", "cant": 1, "largo": 30, "ancho": 20, "alto": 25 }`
- **Response:** `{ "success": true, "data": { "precio_total": 142 } }`
- **Valores válidos tipo_caja:** `cajones_cerrados`, `jaulas`, `palets_medida`, `cunas`, `plataformas_contenedor`, `embalaje_ferias`, `mayor`
- Medidas en pulgadas tal como el cliente las da

### WhatsApp_Leads — Campos actuales
| Campo | Tipo | Descripción |
|---|---|---|
| `Nombre_Contacto` | Text | Nombre del cliente |
| `Articulo` | Text | Producto de interés |
| `Medidas y Peso` | Text | Medidas en pulgadas |
| `Notas` | Text | JSON con todos los datos recolectados + cotizacion_enviada |
| `Historial_Mensajes` | Text | Conversación completa |
| `Estado` | Select | Nuevo / En calificación / Calificado / Vendedor notificado / Cerrado |
| `Origen` | Select | IA de ventas |
| `Descripcion_Lead` | Multiline | Resumen para el vendedor |
| `Clasificacion` | Select | Frío / Tibio / Caliente |
| `Tipo_Interaccion` | Select | Cotización / Consulta / Mixta |
| `Ultima_Actividad` | DateTime | Timestamp último mensaje |

### Límites de APIs
- Groq `openai/gpt-oss-120b` (todos los agentes de n8n desde que se apagó llama-3.3): límite diario — se resetea a medianoche Miami
- Fallback de Marco cuando Groq falla (corregido 14-nov, revisión G54): Groq → Zhipu (`glm-4.5-flash`) → OpenAI (`gpt-6-luna` desde el 17-dic; hoy sin clave: falla y sigue) → Modo Contingencia sin IA.

## VAPI — Marco Voz

- **API Key:** `<VAPI_API_KEY — ver .secrets.local.md>` (token actualizado 2026-06-19)
- **Assistant ID:** `69fedf52-005f-4cde-a87d-5b421e7911b9`
- **Nombre:** MARCO
- **Modelo:** `gpt-4.1-mini` de OpenAI, pagado con el saldo de VAPI (sin clave propia cargada), desde el 15-dic (ítem 818; OpenAI lo apaga el 14-ene). Reemplazo elegido: `gpt-6-luna`, a la espera de la llamada de prueba (ítems 849 y 851). Antes: `gpt-oss-120b` en Groq (un día, fallaba en español) y `llama-3.3-70b-versatile` (retirado). Copias de las configuraciones anteriores en `PROYECTO-SOL/respaldos-locales/` (fuera de git).
- **Voz ID:** `cjVigY5qzO86Huf0OWal` (ElevenLabs `eleven_multilingual_v2`; corregido 11-nov, el de antes era `onwK4e9ZLuTAKqWW03F9`)
- **Primer mensaje:** "Gracias por llamar a Crating Express, soy Marco. ¿Con quién tengo el gusto?"
- **Comportamiento:** empieza en español, cambia a inglés si el cliente habla inglés; pide medidas, peso y descripción, y da el número de WhatsApp para que el cliente escriba y siga la cotización (ítem 821)
- **Workflow n8n:** `📞 CE Voice Agent — Marco (Fusionado)` (ID: `FYKfTJBfgwsMpJV7`) — guarda en WhatsApp_Leads. Nombre corregido 2026-08-22 — se llamaba "Vapi Webhook", renombrado en algún momento antes del 25-jul (ya notado como cambio de nombre en el ítem 175, nunca propagado a esta sección de referencia).
- **Resumen diario:** `📞 CE Voice Agent — Resumen Diario de Llamadas` (ID: `FTa48iKiRIMW5BNB`) — **inactivo desde el 29-jul** (ítem 204, desactivado a propósito junto con otros 6 workflows que mandaban correos de reporte; no borrado, disponible para reactivar).
- **Número:** +1 786-788-0417 (Twilio) — solo llamadas telefónicas reales, NO llamadas de WhatsApp (peer-to-peer cifradas, sin API)

## Otros workflows activos

> **Nota 2026-08-22:** esta tabla se corrigió tras una auditoría completa contra el estado real de n8n — 2 IDs (puente temporal y WA Reply Manual) ya no existen (fueron borrados en alguna sesión sin que quedara documentado el borrado en sí), y `CE Mantenimiento Web` figuraba como activo pese a estar desactivado desde el 29-jul.

| Workflow | ID | Trigger | Estado |
|---|---|---|---|
| ~~CE Mantenimiento Web - Calendario Automático~~ | `T9J845yE4sd8Dde5` | Diario 13:00 | ⛔ **inactivo desde 2026-07-29** (ítem 204) — no borrado |
| ~~📬 CE Gmail Monitor — Detectar Respuestas de Leads~~ | `cJZV7jcwlbFoW5qJ` | Cada hora | ⛔ **inactivo desde 2026-10-31** (ítem 504) — no borrado |
| 🎙️ Marco CE — 06 Procesador de Medios | `5GU89AeWsBZ86FWa` | Sub-workflow (executeWorkflowTrigger) | ✅ 27 nodos — el bug del Switch de ruteo se corrigió el 16-jul (ítem 137); las 4 ramas (audio/imagen/PDF-Excel/Word-PowerPoint) están resueltas sin depender de ninguna API externa salvo la imagen (OpenRouter, key propia de la usuaria) — ver ítems 224-226. Único límite que sigue sin confirmarse: no se puede generar un `media_id` real de WhatsApp desde este entorno para una prueba 100% de punta a punta. |
| 🌐 Analytics Semanal — Webhook Trigger | `ALchVw1UdgFHuDbm` | Webhook `analytics-semanal-g54` | ✅ existe, sin ejecuciones — wrapper que llama a `📊 Analytics AI Semanal — G54` |
| 📤 WA Reply — Respuesta manual desde G54 | `2dat4nEoi8x8iLb2` | Webhook `wa-reply-g54` (clave `wa_reply` registrada en G54) | ✅ activo desde 2026-11-14 (ítem 590). El viejo `IzsQTrOI2SMUJ4xx` lo borramos a propósito el 14-ago porque no pausaba al bot |
| CE Cotizaciones — Formulario web → CRM G54 + aviso al vendedor | `FU8QG1BVmT4r5Kjw` | Webhook `cf7-cotizacion` (Contact Form 7) | ✅ guarda en el CRM de G54 y, desde el 28-nov, avisa por correo al vendedor (ítems 504 y 733). Prueba sin tocar el CRM: `dry_run:true` (+ `aviso_prueba:true` manda el aviso solo a risosadmi) |
| 🔭 Vigía de Modelos de IA — G54 | `DMQYuhLY09EZfoE4` | Lunes 8:00 (Miami) | ✅ activo desde 2026-12-15, ver ítem 815 |
| 👁️ Vigía G54 — Supervisor RRSS | `zTm4tMOV9vMfUDnG` | Cada 2 horas + webhook `vigia-g54` (manual) | ✅ activo desde 2026-07-23, ver ítem 162 |

**Encontrados en diagnóstico del 2026-07-09** (no documentados hasta ahora, copia en `PROYECTO-SOL/agentes-n8n/`):
- **06 Procesador de Medios** — recibe audio/imagen/PDF/Office, transcribe con Groq Whisper, analiza imágenes con Gemini Vision, lee PDFs y convierte Office a texto vía ConvertAPI. Diseñado para que Marco pueda procesar archivos adjuntos por WhatsApp, pero el engine principal (`zAhV8gEsXD8dCrXq`) todavía no tiene el nodo que lo llame — construido pero no conectado.
- **Analytics Semanal — Webhook Trigger** — solo reenvía la llamada al workflow real de Analytics Semanal. Puede ser el punto de entrada pensado para que G54 dispare el reporte semanal por botón, aunque hasta ahora el semanal se ha estado ejecutando directo, no a través de este wrapper.
- **WA Reply — Envío Manual** — pieza de soporte para cuando un humano necesita responder manualmente desde el panel en lugar del bot; conecta con la lógica `¿Bot puede responder?` del engine principal.

**Encontrado en diagnóstico del 2026-07-10:**
- **CE Cotizaciones - CF7 → Airtable + Leads** (`FU8QG1BVmT4r5Kjw`) — recibe envíos de un formulario de contacto (Contact Form 7, plugin de WordPress) del sitio web de CE y los guarda en un Google Sheet de leads. Nunca tuvo ninguna ejecución — parece un flujo de antes de que WhatsApp/Marco fuera el sistema de leads actual. Según el usuario probablemente nadie lo usa, pero se deja activo sin tocar por las dudas (no se borra ni se desactiva).

## Flujos inactivos de la auditoría del 2026-08-08
CE RAQ1, los dos de WordPress y el de prompt desde Google Doc: en `PROYECTO-SOL/historial/claude-md-movido-2026-12-14.md`.

## n8n Tags — Marco

Tag `Alex` (ID: `2CrVJWitAB77MgTJ`) — nombre del tag sin cambiar en n8n, pero el bot se llama Marco.

| Workflow | ID |
|---|---|
| CE WhatsApp Engine — Marco | `zAhV8gEsXD8dCrXq` |
| 📞 CE Voice Agent — Marco (Fusionado) | `FYKfTJBfgwsMpJV7` |
| 📞 CE Voice Agent — Resumen Diario de Llamadas | `FTa48iKiRIMW5BNB` (inactivo desde 29-jul) |
| 📞→💬 VAPI → WhatsApp Handoff | `6UWT1GHKZVvCDcc6` (ID corregido 22-ago — `jfoJDSidx1sJlOrr`, documentado desde el ítem 141, ya no existe en n8n; el workflow real activo hoy con este mismo nombre tiene este otro ID, sin que quede registro de cuándo se recreó) |

### Pendiente de Marco
- [ ] Probar VAPI → WhatsApp Handoff con llamada real. (Lo ya hecho y la idea del módulo de audio, en `PROYECTO-SOL/historial/claude-md-movido-2026-12-14.md`.)

## Planilla Nicaragua

Toda la referencia (Airtable, Netlify, funciones, roles, migración) está en `PROYECTO-SOL/nomify/planilla-nicaragua.md`. Leerla con Read cuando se trabaje en la planilla.

---

# Bubble 54 — se mudó a su propio repositorio

> **Desde el 2026-09-28 Bubble 54 vive en el repo privado `RISOSDIGITALES/Bubble-54` (copia local: `C:\SOLANGE RESPALDOS\Bubble-54`), con sus 101 commits de historial.** Todo trabajo de Bubble se hace ahí, nunca en este repo: ahí está su propio `CLAUDE.md` con la arquitectura, cómo levantarlo, las credenciales demo y su historial de cambios. En este repo ya no queda código de Bubble; las entradas viejas del changelog de abajo que hablan de Bubble/Vox54 quedan solo como registro.

---

## Modelo de reporte diario

El reporte se escribe en primera persona, en tono conversacional, siguiendo el orden cronológico del día. Incluye contexto humano (reuniones, personas involucradas, interrupciones), no solo lo técnico. Se menciona qué salió mal y cómo se resolvió. Termina con dónde se paró y por qué. Sin bullets ni headers internos — todo en párrafos corridos.

**Voz — regla explícita (agregada 2026-07-31 tras confusión real, cuarta corrección seguida sobre este mismo pedido):** primera persona significa la usuaria narrando su propio día, no Claude narrándole a ella. Nada de "vos/te dije/me pediste" — es un relato de una sola voz ("hoy revisé...", "encontré...", "decidí..."), tratando el trabajo hecho con la herramienta como su propio trabajo, como en los últimos reportes.

**Entrega — regla explícita (agregada 2026-07-31 tras confusión real, segunda vez que pasa):** guardarlo en este archivo NUNCA es suficiente por sí solo. Cada vez que se pide "haz el reporte" (o equivalente), el texto completo se pega directo en el chat, en la misma respuesta — no un resumen, no un aviso de que ya se guardó, el reporte entero y tal cual quedó escrito. Guardarlo en CLAUDE.md es necesario para la bitácora, pero es un paso aparte del pedido real: que la usuaria lo lea ahí mismo.

**Extensión — regla explícita (agregada 2026-07-31, mismo día, tercera corrección seguida sobre este mismo pedido):** máximo 2-3 párrafos, sin excepción, sin importar cuántas cosas pasaron en el día. No es un resumen de todo lo que se hizo con lujo de detalle — es el pulso del día. Se condensan varios hallazgos relacionados en una sola frase en vez de dedicarle un párrafo a cada uno; se prioriza el hilo humano de la conversación (qué pediste, qué encontré, cómo seguimos) sobre el detalle técnico de cada fix, que ya vive en el changelog numerado si hace falta consultarlo.

**Corte de día — regla explícita (agregada 2026-07-16 tras confusión real):** el usuario marca el inicio de un nuevo día saludando ("Buenos días" o equivalente) al arrancar la conversación de esa jornada. Ese mensaje es el corte — todo lo que se documenta o reporta como "hoy" empieza ahí, nunca antes, sin importar si la sesión de Claude Code sigue siendo la misma conversación técnica que la del día anterior (esta plataforma no reinicia sesión por medianoche). Al escribir una entrada nueva en el changelog numerado o en la bitácora de reportes, verificar contra este corte antes de fechar algo como el día en curso — no asumir por la fecha del sistema ni por continuidad de la conversación. Si hay duda real sobre dónde cae el corte, preguntar antes de fechar, no adivinar — fechar mal un ítem del changelog es peor que preguntar.

**Ejemplos:** los últimos reportes, al final de este archivo (el de 2026-05-05 está en `PROYECTO-SOL/historial/reportes/2026-05-05-ejemplo.md`).

---

**Ítems 143 a 322 del changelog (2026-07-17 al 2026-09-02) archivados en `PROYECTO-SOL/historial/changelog-1-items-143-322-2026-07-17-a-09-02.md`** — se movieron ahí el 2026-09-18 porque este bloque solo representaba el 62% del tamaño total de este archivo, cargado entero en cada sesión nueva — la causa real de que las conversaciones se quedaran sin contexto en horas en vez de semanas. Nada se perdió, es el mismo texto exacto. Si hace falta ese historial (Distribution AI, Marco, Community AI, Sales AI Motor, Analytics, Ideas AI, Content AI, las primeras semanas de Bubble 54), leer ese archivo puntualmente con la herramienta Read — no hace falta cargarlo entero.

**Ítems 323 a 440 (2026-09-04 al 2026-10-16) archivados en `PROYECTO-SOL/historial/changelog-2-items-1-142-y-323-440-hasta-2026-10-16.md`** el 2026-10-23, mismo criterio. Leer ese archivo puntualmente con Read si hace falta.

**Ítems 441 a 505 (2026-10-16 al 2026-10-31) archivados en `PROYECTO-SOL/historial/changelog-3-items-441-505-2026-10-16-a-10-31.md`** el 2026-10-30 (los 489 a 505, el 2026-11-03), mismo criterio. Leer ese archivo puntualmente con Read si hace falta.

**Ítems 506 en adelante (desde 2026-11-03) archivados en `PROYECTO-SOL/historial/changelog-4-items-506-en-adelante-desde-2026-11-03.md`** a medida que pasan los 2 días, mismo criterio.

840. **Corte de día 17-dic — diagnóstico limpio; Don Marc sin pedidos nuevos** (2026-12-17): 43 flujos (39 activos), 0 errores desde el 16-dic 20:00 UTC; solo disparadores. Cola de posts vacía (empresas 1 y 6); panel, docs y firma de Meta sin cambios. Notion (entrada del 16-dic, «MUY BIEN», «GRACIAS por el RESUMEN»): todo «ok»; sobre la prueba de Grillo que no valió, «ohhhh»; sin preguntas. Ítems 812 a 832 archivados.

841. **Marco y Community AI, probados con la IA real (Groq): las correcciones funcionan** (2026-12-17). Con el código vivo y sin enviar nada: la IA de Marco volvió a fallar en las 3 preguntas (ofreció devolución, pidió el correo tras decir que el seguro no está incluido, trató la escultura como ya rota) y el control cambió las 3. Community AI contestó en inglés los 2 comentarios y el «free pickup and delivery» inventado no salió. Detalle: en uno de los 2, Groq escribió mal las etiquetas («RESPUE», «INTENT») y salió la respuesta fija de WhatsApp, en inglés y correcta, pero sin contestar la pregunta. Gastó 23.613 de las 200.000 unidades del día. Se repite con `node scripts/probar_agentes_ia_real.js` (desde `PROYECTO-SOL`, unos 5 minutos). Corregido en el ítem 842.

842. **Community AI entiende las etiquetas mal escritas o traducidas** (2026-12-17), para todas las empresas y con el sí de la usuaria. Si la IA escribe «RESPUE», «RESPONSE» o «INTENT» en vez de la etiqueta exacta, ahora se usa su respuesta en lugar de la fija; también lee «hot» y «warm» como caliente y tibio (antes contaban como frío). La respuesta sigue pasando por los controles de precios, promesas y enlaces. Probado: 13 casos en local (con etiquetas correctas, todo sale idéntico), el caso real de hoy dentro de n8n en un flujo temporal ya borrado, y 2 comentarios con Groq después de aplicarlo: las promesas inventadas no salieron. En esos 2 la IA escribió bien las etiquetas, así que la variante no se vio en vivo. Copia anterior en `respaldos-locales/`. **Falta:** verlo en un comentario real.

843. **Content AI y Reels AI: el control de promesas también frena «nuestra entrega el mismo día garantiza…»** (2026-12-17), con el sí de la usuaria. Solo miraba lo que venía después de «garantiza»; ahora también mira si el sujeto es la entrega, y suma «never miss a shipping window». Sales AI y Community AI no tenían el hueco (comprobado). Probado: 96 de 96 casos en local; en 121 posts ya publicados frena 33 frases (antes 27), las 6 nuevas bien frenadas; y en flujos temporales ya borrados, con IA real, las dos corrigieron la frase («…is available»). Copia anterior en `respaldos-locales/`. No cubre «ensures / asegura» ni promesas con otras palabras. **Falta:** verlo en el próximo post real.

844. **Grillo: ordenar tareas, primera prueba válida** (2026-12-17). Arrancó al tercer intento (chequeos de 134, 66 y 24 s); contestó `gemini-3.5-flash` en 7,5 min con 6 llamadas. Comparado con Notion: las 16 tareas, sus fechas, los conteos y las 12 sin movimiento, todo correcto (el 16-dic el modelo chico falló justo en eso), y lo del ingeniero y Don Marc bien apartado. **Falla:** lo de «Hoy» y «Esta semana» es vago («continuar el seguimiento…») y llama «activa» a una fila «Sin empezar»: esas dos páginas solo traen una base adentro y no la abrió. También puso que Don Marc «convoque» cuando la página dice que él va a poner la secuencia. El script suma `-tope` (segundos del chequeo; 60 por defecto). **Ajustada el mismo día (0.2.4, ya en su Grillo):** abre las bases internas, exige un paso escrito para «Hoy» y «Esta semana», y admite «Hoy: nada pendiente». Revisadas a mano, las dos no tenían pendientes: la del 22-oct tiene todo en «Listo» y la del 29-nov solo una nota. Probada el mismo día, **no vale:** el chequeo pasó, pero Google se saturó a mitad y la respuesta la escribió el chico (abrió las bases y dejó «Hoy» vacío, pero puso una tarea en dos grupos y equivocó fechas y conteos). **Falta:** verla con el modelo bueno.

845. **Grillo: el reporte y la revisión de llamadas, bien** (2026-12-17). **Reporte** (habilidad sin cambios, `gemini-flash-latest`, 2,2 min): cubre todo el día sin inventar y con el formato pedido; alguna palabra fuera del tono de la usuaria («pifiar»). **Llamadas** (0.2.1): pedido dos veces al modelo bueno, contestó el chico por saturación y encontró 5 de 6 errores: se salteaba lo que Marco no preguntó. Ahora la respuesta trae un repaso escrito de 7 preguntas y los datos por turno: con el modelo chico, 6 de 6, y una llamada inventada sin errores salió «bien», sin fallas inventadas (`pruebas/llamada-marco-buena.txt`). Una corrida de cada una; el ajuste se hizo con la misma llamada de 6 errores. **Falta:** verla con una llamada real.

846. **Content AI y Reels AI: frenan también «para que tu carga llegue segura y a tiempo»** (2026-12-17), para todas las empresas y con el sí de la usuaria. La misma promesa pasaba con «asegura», «llegue» o «arrives»: ahora se frena si promete cómo o cuándo llega algo y los datos de la empresa no lo dicen; los consejos, las preguntas y el cumplimiento de normas pasan. También se les pide no escribirlo, aunque la IA igual lo hizo en 1 de 2 posts de prueba y lo frenó el control. Probado: 120 de 120 casos en local; en 184 publicaciones con texto frena 65 frases (antes 32), las 33 nuevas leídas una por una; y con IA real, en flujos temporales ya borrados, 3 de 3 correcciones limpias. Aplicado; copias en `respaldos-locales/`. Costo: más posts van a pasar por la corrección (55 de 184, antes 31). **Sales AI y Community AI tienen el mismo hueco** («tu carga llegará segura y a tiempo»): **aplicado el mismo día con el sí de la usuaria**, solo cuando afirma el resultado; la oración pasa a «te lo confirma nuestro equipo». Con IA real se escapó «we ensure timely delivery and safe arrival»: sumado en los cuatro agentes, y repetido sale bien (60 de 60 en local). Marco, en el ítem 854. **Falta:** verlo en un post, un comentario y un chat reales.

847. **OpenAI apaga `gpt-4.1-mini` el 14-ene-2027 (la voz de Marco) y ya apagó `gpt-image-1.5` el 1-dic; el vigía ahora avisa con fecha** (2026-12-17). Según la página oficial de OpenAI. `gpt-4.1-mini` es la voz de Marco en VAPI y el último respaldo de 11 flujos de n8n (y figura en `worker/agent.py` de Bubble); `gpt-image-1.5` es el del generador de imágenes de G54 (`1rsqmFabW5PjnlHy`), que no tiene respaldo: es probable que ya falle, **no comprobado** (usa la clave paga; no hay ejecuciones guardadas). El vigía (`DMQYuhLY09EZfoE4`) ahora lee esa página, sin clave ni costo, y avisa desde 60 días antes; probado en una copia temporal, también con la página caída. La lista de VAPI no sirve: todavía incluye el modelo de Groq retirado en agosto. El modelo de voz está escrito a mano en «🔎 Modelos en uso»: si se cambia en VAPI, cambiarlo ahí. **Falta, con el sí de la usuaria:** (1) ~~modelo de imágenes~~ (hecho, ítem 848); (2) ~~modelo de voz~~ (hecho, ítem 849); (3) ~~los 11 respaldos~~ (hecho, ítem 850).

848. **Generador de imágenes de G54: estaba caído desde el 1-dic y volvió** (2026-12-17), para todas las empresas. Con 2 llamadas a OpenAI autorizadas por la usuaria: `gpt-image-1.5` contestó «does not exist» y `gpt-image-2.6-flare` generó una imagen buena en 13 s (unos US$0,03). Solo cambia el nombre del modelo; mismos tamaños y calidad. Copia anterior en `respaldos-locales/`. Nadie se enteró porque el flujo no guardó ejecuciones recientes y no tiene modelo de respaldo; desde hoy el vigía avisa antes (ítem 847). **Falta:** apretar el botón de generar imagen en un post del panel (cuesta otros US$0,03): el paso de subir y guardar la imagen no se volvió a probar.

849. **Voz de Marco: `gpt-6-luna` conversa bien en simulaciones** (2026-12-17), reemplazo de `gpt-4.1-mini` (se apaga el 14-ene). El chat de VAPI sigue pidiendo tarjeta, así que se probó directo en OpenAI con sus instrucciones vivas: 60 llamadas con el sí de la usuaria, menos de US$0,05. Con el razonamiento por defecto, 8 conversaciones (6 en español): ningún precio ni promesa de mensaje, no garantizó la llegada, dio el número y preguntó cómo los conoció en todas; 6 se despidieron en un solo idioma y 2 se cortaron por el límite de turnos de la prueba. Demora hasta la primera palabra: 1,3 s de mediana, 3,8 s la peor (sin contar la voz). Sin razonamiento (`none`, 2 conversaciones), 1,0 s, pero repitió una pregunta y se despidió sin esperar la respuesta: no conviene. No se midió `gpt-4.1-mini` para comparar ni el nivel `low`. Se repite con `scripts/probar_voz_marco.py`. **Cambiado en VAPI el mismo día con el sí de la usuaria** (solo el modelo; copia en `respaldos-locales/vapi-marco-2026-12-17-antes-gpt-6-luna.json`) y en el vigía. **Falta:** la llamada real (prueba pendiente 7), sobre todo la demora.

850. **Los 11 respaldos de OpenAI en n8n pasan a `gpt-6-luna`** (2026-12-17), con el sí de la usuaria. No alcanzaba con cambiar el nombre: el modelo nuevo rechaza `max_tokens` y `temperature`; ahora van `max_completion_tokens` y la temperatura por defecto. Probado con 4 llamadas a OpenAI (2 mostraron los rechazos, 2 salieron bien) y armando en local el pedido de los 11; no se corrieron los flujos enteros. Aplicados y activos; copias en `respaldos-locales/respaldo-openai-2026-12-17/`. **Ojo:** la credencial de los 11 («OpenAI — G54») figura sin clave cargada, así que ese último respaldo hoy no contesta: los flujos dependen de Groq y Zhipu, como antes. Cargarla es decisión de plata de la usuaria.

851. **Voz de Marco: de vuelta en `gpt-4.1-mini` hasta la llamada de prueba** (2026-12-17), la usuaria dejó la decisión en mis manos. Las simulaciones del ítem 849 no incluían la función de cortar la llamada; OpenAI solo la admite en `gpt-6-luna` sin razonamiento (por Chat Completions) y VAPI no aclara cómo lo resuelve. Marco atiende clientes y la llamada no era hoy. Solo cambió el modelo; copia de la otra configuración en `respaldos-locales/vapi-marco-2026-12-17-con-gpt-6-luna.json`. El vigía quedó al día: va a avisar cada lunes hasta que se cambie.

852. **Ideas AI: el paso de tendencias ya sirve para cualquier rubro** (2026-12-17). Estaba pensado para carga: pedía fijarse en aduanas y fletes, con un ejemplo de embalaje, y buscaba el rubro en español en noticias en inglés. Ahora hay búsquedas para 18 rubros, la IA recibe qué hace la empresa y el ejemplo es neutro. Además, la oración que promete plazos, garantías o llegada a tiempo se quita de la idea (la IA lo hizo en 2 de 2 pruebas con Crating Express aunque se le prohibió). Probado: 3 empresas (Crating Express, hotel y una clínica inventada) con noticias y Groq reales en un flujo temporal ya borrado, y 10 casos del control en local. No evita servicios inventados con otras palabras. Copia anterior en `respaldos-locales/`; script `parche_tendencias_ideas.py`. **Falta:** verlo en la próxima corrida semanal.

853. **Revisión de los 39 flujos activos** (2026-12-17), solo lectura: todos tienen aviso de errores (menos el propio avisador), ninguno llama a un flujo apagado y las entradas que gastan, guardan o publican verifican quién llama. Nada de Crating Express en los agentes de la plataforma, fuera de lo corregido en el 852, comentarios y la excepción a propósito del Telegram Router. El WhatsApp del flujo posterior a la llamada no puede salir: depende de una función que Marco ya no tiene. La clave de n8n está escrita en dos pasos del Vigía (dentro de n8n; en el repo va tachada).

854. **Marco por WhatsApp ya no asegura fechas ni que la carga llegue «segura y a tiempo»** (2026-12-17). Con la IA real falló en 2 de 5 preguntas («podemos tener la caja lista para el viernes», «ensure timely delivery»). Ahora esa oración se cambia por «el plazo depende del volumen y de cuándo confirmes; la fecha exacta te la confirma el equipo», en el idioma del mensaje, y el resto queda igual; si ya pone la condición («antes de las 10 am, según el volumen»), pasa. Probado: 46 de 46 casos en local (los 27 anteriores salen idénticos) y 3 preguntas con Groq, las 2 malas corregidas (el ajuste del idioma, posterior, solo en local). Copia en `respaldos-locales/marco-03-original-antes-plazo-2026-12-17.json`. No cubre promesas con otras palabras. El control de Ideas AI (ítem 852) corrió dentro de n8n en un flujo temporal ya borrado: 3 de 3. **Falta:** verlo en un chat real.

855. **Sales AI y Community AI tampoco aseguran una fecha («lista para el viernes»)** (2026-12-17), para todas las empresas. La IA lo hizo en 2 de 2 comentarios de prueba y el control no lo frenaba; ahora esa oración pasa a «te lo confirma nuestro equipo» (el enlace de WhatsApp se conserva), salvo que tenga condición, hable de una cotización o la empresa lo diga en sus datos. De paso, Marco (ítem 854) ahora también frena «te la entregamos el lunes» y «llegará el martes». Probado: 81 de 81 y 49 de 49 casos en local, y con Groq 4 de 4 corregidos (2 de Marco, 2 de Community AI); Sales AI se probó con IA en el ítem 856. Copias en `respaldos-locales/*-antes-fecha-2026-12-17.json`. Los plazos en días y las fechas con número, en el ítem 856. **Falta:** verlo en un chat y un comentario reales.

856. **Los tres agentes tampoco inventan plazos («lista en 3 días», «el 20»)** (2026-12-17), Sales AI y Community AI para todas las empresas, y Marco. Pasan si la empresa tiene ese mismo plazo en sus datos (hoy, ni Crating Express ni Orison tienen plazos en días). Probado: 97 de 97 y 56 de 56 casos en local; Sales AI con Groq, 3 preguntas: aseguró el viernes y el 20 de diciembre, y las dos salieron corregidas. La tercera contestó «we can build it the same day, no extra charge» y pasa, porque el perfil de la empresa ofrece el mismo día; le faltó aclarar que depende del volumen. Para próximos cambios: `scripts/reemplazar_traba.py` (pone en n8n la función del disco) y `probar_agentes_ia_real.js <carpeta> sales` con `PREGUNTAS='…|…'`. Copias en `respaldos-locales/*-antes-dias-2026-12-17.json`. **Falta:** verlo en conversaciones reales.

857. **Corte de día 18-dic — diagnóstico limpio; Don Marc sin pedidos nuevos** (2026-12-18): 43 flujos (39 activos), 0 errores desde el 17-dic 20:00 UTC; solo disparadores. Cola de posts vacía (empresas 1 y 6); panel, docs y firma de Meta sin cambios. Notion (entrada del 17-dic, «MUY BIEN», «GRACIAS por el RESUMEN»): todo «ok» y «Bien Sol», sin preguntas. Ítems 833 a 839 archivados. `n8n-mcp` cargó al abrir la app.

858. **Grillo: ordenar tareas (0.2.4) vale con el modelo bueno** (2026-12-18). Chequeo de 139 s (`-tope 150`), respuesta de `gemini-3.5-flash` en 9,5 min. Cumple lo esperado: 16 tareas, «Hoy» y «Esta semana» vacíos (no hay pendientes en Notion), la del 22-oct para cerrar, la del 29-nov sin un paso claro, 12 sin movimiento (las mismas del 17-dic) y lo del ingeniero y Don Marc apartado; ya no dice que Don Marc «convoque». Cierra al final con una frase en broma. Salida en `hermes/pruebas/salidas/ordenar-20261218-0926.txt`. Cierra la prueba del ítem 844.

859. **Los tres agentes ya no ofrecen el «mismo día» sin condición, ni recoger «mañana»; Sales AI y Community AI no leían las FAQ** (2026-12-18), Sales AI y Community AI para todas las empresas, y Marco. Con Groq ofrecían el mismo día sin condición 6 de 6 veces (Marco ya lo condicionaba) y prometían recoger «tomorrow morning». Ahora: si algún dato de la empresa condiciona el mismo día, se agrega «(según la disponibilidad y la hora en que confirmes; te lo confirma nuestro equipo)»; si ningún dato lo menciona, se quita; «recoger / pick up» con fecha se frena como «entregar». Marco lo cambia por la condición de CE (volumen, antes de las 10 am). Causa: el control no leía las FAQ (`faqs` del bot-config), donde CE tiene la condición; **ni Sales AI ni Community AI se las pasan a la IA**, aunque un comentario diga que sí. Ahora solo las lee el control. Probado: 116/116 y 36/36 en local, y con Groq 6 de 6 corregidas; 0 errores en vivo. Un error mío (el guion especial de «same‑day» hacía fallar el control) se vio en local antes de cargar las FAQ. Copias en `respaldos-locales/*-mismodia*-2026-12-18.json` y `*-faqs-2026-12-18.json`. (1) Las FAQ a la IA: hecho con el sí de la usuaria (ítem 860). Los textos de CE sin la condición: corregidos en el ítem 863.

860. **La IA de Sales AI y Community AI recibe las FAQ de cada empresa; el control frena horarios inventados** (2026-12-18), para todas las empresas y con el sí de la usuaria. Las FAQ del bot-config se suman al prompt solo si la empresa las tiene (tope 12.000 caracteres), con el pedido de repetir la condición. Con Groq: Sales AI contestó 3 de 3 con las FAQ (código postal para el costo, horario de 8 a 4, «antes de las 10 am»); Community AI condicionó el «mismo día», pero inventó horarios («8 am‑5 pm», «sábados desde las 9 am»). Por eso el control ahora quita la oración que da una hora que no figura en los datos de la empresa (y ya no corta las oraciones en «a. m.»). Probado: 126/126 en local, respuestas reales con datos de CE (frena el 5 pm y deja las 6 correctas) y con Groq 2 de 2 frenadas; 0 errores en vivo. Costo: unas 19.000 unidades de Groq por cada 3 mensajes de prueba (el prompt de CE ya era largo). Scripts `parche_faqs_a_la_ia.py` y `reemplazar_traba.py` (ahora con `BASE=vivo`); copias en `respaldos-locales/*-faqs-ia-2026-12-18.json` y `*-horas-2026-12-18.json`. **Falta:** verlo en un chat y un comentario reales.

861. **Marco tampoco inventa horarios; detecta «we can do same day»** (2026-12-18). Con Groq inventó horarios en 2 de 3 preguntas («sábados de 9 am a 5 pm», «dejar la pieza hasta las 5 pm»; los datos dicen lunes a viernes, 8 a 4). Ahora la oración con una hora que no está en sus datos (prompt + FAQ) pasa a «Ese horario te lo confirma el equipo», como en Sales y Community (ítem 860); el «mismo día» ya no exige palabras como «entrega». Probado: 42/42 en local (`prueba_mismo_dia_marco.js`, contra la versión de la mañana) y con Groq 4 preguntas: frenó el «5 pm» y dejó las correctas; una conversación real después del cambio, sin errores. Community AI tiene la regla de no inventar horarios en el prompt y la incumple: lo cubre el control. Content AI y Reels AI no se tocaron: el «mismo día» sin condición sale del perfil de CE (decisión pendiente, ítem 859). Copia en `respaldos-locales/marco-03-antes-marco2-2026-12-18.json`.

862. **El seguimiento de las 23 h sale en el idioma del cliente** (2026-12-18), con el sí de la usuaria; Sales AI para todas las empresas, y Marco. Antes salía siempre el texto de la empresa en español. Sales AI ahora guarda el idioma que ya detectaba (`datos_calificacion.idioma`, solo si está seguro); si es inglés, usa `msg_followup_24h_en` de la empresa si existe, o un texto genérico en inglés si el suyo está en español. Marco ya guardaba el idioma: manda la versión en inglés del texto de CE, escrita en el código (si cambia el texto de CE en G54, cambiarla también). Probado: 13/13 en local (`prueba_seguimiento_idioma.js`) y Sales con Groq, 2 mensajes: guardó «inglés» y «español». Hoy las 4 conversaciones de CE son en español: no cambia nada para ellas. Copias en `respaldos-locales/*-seguimiento-idioma-2026-12-18.json`. Revisado también: ninguna de las 184 publicaciones trae horarios, así que Content AI y Reels AI no necesitan el control de horarios. **Falta:** verlo con un cliente real en inglés.

863. **Crating Express en G54 ya no ofrece el «mismo día» sin condición** (2026-12-18), con el sí de la usuaria. Seis textos pasaron a decir «según el volumen y la hora de confirmación» (antes de las 10 am, como ya decía la FAQ principal): descripción, propuesta de valor y objetivo del perfil (`PATCH /api/company-profile`), la línea del `system_prompt` del bot-config (`PUT /api/whatsapp/config`) y, en la estrategia, el resumen y la FAQ «¿Entregan el mismo día en Miami?» (reenviada completa por `POST /api/agent/rrss/estrategia`, como «Guardar Línea Base»). Verificado: en cada parte cambiaron solo esos campos. Las palabras clave «same day delivery» quedan igual. «Sí, somos la opción más rápida de Miami» (FAQ del bot-config) pasó a «Sí, trabajamos rápido» el mismo día, con el sí de la usuaria (`suavizar_mas_rapida_ce.py`; solo cambió `faqs`). Queda en la descripción del perfil «nos posiciona como líderes en el sector», sin tocar. Script `corregir_mismo_dia_ce.py`; copia anterior en `respaldos-locales/g54-empresa1-antes-ce-mismo-dia-2026-12-18.json`. **Falta:** verlo en el próximo post de Content AI.

## Error conocido

`API Error: 400 messages: text content blocks must be non-empty` — ocurre en la interfaz web de Claude Code (no en n8n) cuando el historial de conversación tiene bloques de texto vacíos tras llamadas a herramientas. Es un bug de la plataforma. Si ocurre: iniciar nueva sesión; este archivo CLAUDE.md proporciona todo el contexto necesario automáticamente.

## Historial de cambios relevantes

Ítems 1 a 142 (hasta el 2026-07-16) y la sección vieja de Nomify (fuera de nuestro alcance) archivados en `PROYECTO-SOL/historial/changelog-2-items-1-142-y-323-440-hasta-2026-10-16.md` el 2026-10-23.

---

## Reportes Diarios

> Solo los últimos 3 reportes (regla cambiada el 2026-10-30, antes 7 días, para gastar menos uso: CLAUDE.md se carga entero en cada sesión). Al agregar uno, mover el más viejo a `PROYECTO-SOL/historial/reportes/AAAA-MM-DD.md`.

---

### 2026-12-17 (Jueves)

Arranqué con la rutina: cero errores y los comentarios de Don Marc del DEC16, que dejó todo aprobado y sin preguntas. La mayor parte del día fue para que los agentes no prometan lo que la empresa no puede asegurar. Los probé con la IA real, sin enviar nada a nadie, y aparecieron frases como «podemos tener la caja lista para el viernes» o «tu carga llegará segura y a tiempo». Ahora Marco, Sales AI y Community AI cambian esa parte por un aviso de que la fecha la confirma el equipo, y Content AI y Reels AI la corrigen antes de guardar el post; salvo Marco, que es de Crating Express, vale para todas las empresas de G54. También corregí en Facebook un post ya publicado que garantizaba la entrega el mismo día, y me queda uno parecido en Instagram. Además, Ideas AI buscaba tendencias pensando solo en carga y ahora las busca según el rubro de cada empresa.

Al revisar los modelos de IA encontré que el generador de imágenes de G54 no funcionaba desde el DEC01, porque OpenAI retiró el modelo que usaba; lo cambié por uno nuevo y ya genera, aunque falta probarlo desde el panel. La voz de Marco usa otro modelo que se apaga el JAN14: ya elegí el reemplazo y conversó bien en simulaciones, pero lo dejo para cuando pueda hacer una llamada de prueba, a más tardar la primera semana de enero. El vigía de los lunes ahora avisa con la fecha de apagado, para que esto no vuelva a pasar sin que nos enteremos. En Bubble también actualicé los modelos de OpenAI que se van a apagar.

Con Grillo salió la primera prueba válida de ordenar mis tareas: leyó bien las 16, con sus fechas, pero fue vago en lo que tocaba hacer hoy. Lo ajusté y al repetirla Google se saturó a mitad de camino y contestó el modelo chico, así que la repito mañana temprano. El reporte del día y la revisión de llamadas le salieron bien. Todo quedó subido.

---

### 2026-12-16 (Miércoles)

Arranqué con la rutina: cero errores, la cola de posts vacía y los comentarios de Don Marc del 15, que aprobó todo sin dejar preguntas y sobre Grillo escribió que le maravilla aún más y que su propio Claude lo sorprendió con el contenido nuevo de G54. Cerré lo que había quedado a medias: que Community AI conteste en el idioma del comentario y no siempre en español, y de paso tapé un hueco del control de promesas, que dejaba pasar un «servicio a domicilio sin cargo» que la empresa no ofrece. También subí a dos minutos la espera de los conectores para que el de n8n cargue al abrir la app, que dos días seguidos se quedaba sin tiempo.

El grueso del día fue la prueba de saturación que pediste: en vez de inundar los sitios de verdad, que habría molestado a Meta, a Groq y a clientes reales sin mostrar nada útil, les tiré a los agentes y a Bubble entradas enormes y maliciosas contra el código vivo, acá en la máquina y sin enviar un solo mensaje. Las trabas de ayer aguantaron todo, incluso cien mil caracteres de golpe. Aparecieron cuatro fallas, todas de código viejo que ya estaba ahí: un filtro de Community que dejaba pasar enlaces con terminaciones raras, otro que tardaba veintidós segundos con un texto gigante, un agente que reventaba si la IA devolvía un número en vez de texto, y en Bubble una función de limpieza de registros que se trababa casi un minuto y medio con un texto enorme. Las cuatro quedaron corregidas y las volví a probar; para confirmar que no rompí nada corrí las baterías completas de los dos proyectos, que pasaron todas, y para eso prendí un momento la base de datos de Bubble, que después apagué.

Todo quedó subido, G54 y Bubble cada uno a su repositorio, y el uso semanal está en 20 %. La prueba de Grillo para ordenar tareas la intenté de nuevo pero no valió: Google estaba saturado y contestó el modelo chico, que se equivocó en las fechas, así que queda para otro día con el modelo bueno. Al final me preguntaste por el enlace del Nomify en el servidor de Orison: es nomina.orison.us, la versión en Express y MariaDB que mantiene el ingeniero, no el Netlify viejo.

---

### 2026-12-15 (Martes)

Arranqué con la rutina: cero errores, la cola de posts vacía y los comentarios de Don Marc del 14, que dio el visto bueno y no dejó pedidos nuevos. Después hice un simulacro del aviso de errores, que llegó bien por Telegram y correo, y a raíz de lo que pasó ayer con Marco dejé un vigía que cada lunes revisa si alguno de los modelos de IA que usamos fue retirado. También volví sobre la voz de Marco: en las simulaciones el modelo nuevo fallaba en español, porque daba por enviado un WhatsApp que el cliente no había autorizado y repetía preguntas, así que lo cambié a gpt-4.1-mini. Además decidí que Marco no escriba primero por WhatsApp: al final de la llamada da el número para que escriba el cliente. Falta confirmarlo con una llamada real.

Buena parte del día fue de Grillo. Ahora él y Claude se pasan tareas y se avisan en el momento, y probé que levanta y apaga un servidor local. Descubrí que a veces contestaba con un modelo más limitado porque las pruebas gastaban el cupo gratis de 20 llamadas por día, y lo corregí. Mejoré tres de sus habilidades y le sumé dos: escribir mensajes cortos y revisar un post antes de aprobarlo. Al probar esta última con posts reales apareció que uno ya publicado de Crating Express garantiza la entrega el mismo día, algo que su perfil no respalda. Por eso agregué un control en Content AI y en Reels AI, para todas las empresas de G54: si el texto promete una garantía, un descuento o una cifra que la empresa no tiene en sus datos, lo corrige antes de guardarlo, y si no puede, no lo guarda y avisa. Ese post lo dejé como está por ahora.

Todo quedó subido y el uso semanal está en 12 %. Mañana, con el cupo renovado, sigo con las pruebas de Grillo en el modelo bueno.

- El inventario de tareas de RISOS quedó en la papelera de Notion con la sección anterior. ¿Lo paso a la nueva de Paperclip? Ojo: ahí proponía que RISOS todavía no necesita un agente coordinador.

---
