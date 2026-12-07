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

Cambios ya hechos y probados por partes (código de producción con entradas simuladas o flujos temporales), que todavía no se confirmaron con un caso real de punta a punta. Al confirmar uno, sacarlo de acá y anotarlo en el ítem del changelog que corresponda.

1. ~~Foto real a Marco por WhatsApp~~ — confirmada el 16-oct con la conversación real de Lu (ítem 440).
2. ~~Nota de voz y PDF a Marco por Telegram~~ — confirmados el 3-dic (ítem 749): transcribe y lee el PDF bien.
3. **"Ejecutar seguimiento IA" enviado de verdad** (ítems 397 y 406): solo se probó con números inventados y con la ruta de Telegram en local. Telegram confirmado el 05-oct (la usuaria apretó el botón en su trato 210 y le llegó el mensaje; ejecución 19:27 UTC sin errores). Falta: por WhatsApp, escribirle a Marco desde un número real y, antes de 24h, apretar el botón. Probar también dos clics seguidos (el segundo no manda). Ojo: G54 responde `ok:true` aunque no se envíe.
4. ~~Informe mensual del 28-oct~~ — confirmado el 28-oct: compara contra `linea_base` (ítem 467).
5. ~~Logo en los correos de Camila~~: cargado el 26-oct (ítem 461); correo real enviado el 11-nov a anget3747@gmail.com (ítem 558), falta que la usuaria confirme cómo se ve.
8. **Primer Reel real** (ítems 456, 458 y 559): probado el 11-nov con un video de prueba en el pedido 2 (post 214, borrador). Reels AI escribe bien el texto, pero G54 no le avisa: falta registrar la clave `rrss_reel` en `/api/agent-endpoints` (apuntando a `reel-subido-g54`). G54 sí manda `pedido_id`. La clave no está en el catálogo de G54 (422 al registrarla): pedido al ingeniero en el Éxodo (11-nov). Revisado el 2-dic: sigue sin estar en el catálogo (24 claves, 23 registradas). Después, repetir con un video real en el pedido 1.
6. **Botón "Ejecutar" de Prospección (paso 7):** el flujo `jg5SENgRpe2wLBTn` quedó rehecho y activo el 28-oct (ítem 474), con Foursquare y Tavily en vez de Google. Corrida real confirmada el 28-oct (tratos 226 y 227 de Crating Express). El 6-nov (ítem 528) Hunter se consultó en una corrida real y respondió bien, pero no tenía correo para ese dominio. Falta ver un correo encontrado por Hunter: va a salir solo en las corridas reales (Hunter cobra solo cuando encuentra).
7. ~~**Llamada real a Marco por teléfono (VAPI)**~~ — confirmada el 04-nov: una llamada transferida desde Bubble llegó al +1 786 y Marco contestó con `groq / llama-3.3-70b-versatile` ("Gracias por llamar a Creating Express. Soy Marco…", 43 s, US$0,085). Detalles vistos: la voz dice "Creating/Krating Express" y se despidió en inglés aunque le hablaron en español. **Despedida corregida el 11-nov (ítem 564): falta una llamada real en español para ver que se despida en español y corte.**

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

**Para la próxima sesión (actualizado el 7-dic):**

*Para hacer ya:*
1. ~~Razón social en documentos~~: decidido por la usuaria el 25-nov, se deja como está («Kabendish Corp.» en G54 y el pie de Camila, «Kabendish» en el cotizador). El inventario de tareas que se repiten y lo de RISOS siguen por WhatsApp.
1b. **7 borradores de Camila (Miami Art Week, ids 32-38, ítem 718):** ya revisados por la usuaria; **no se aprueban** hasta que G54 tenga más opciones de edición para Camila (pedido al ingeniero en el Éxodo, editor de plantillas de correo). No volver a proponerlos como tarea. **Trato 288** (pedido real por la web del 24-nov, ítem 714): que el vendedor confirme tipo de caja y fecha.
2. **Paquete de Mónica v15:** está en git, en `docs/monica-v15/` de `DESARROLLO_SOL` (decidido el 23-nov: el ingeniero lo toma de ahí; copia en `C:\SOLANGE RESPALDOS\agente-correo-monica-SOL\v15-SOL\para-el-ingeniero\`).
3. **Mandar a Silvia el mensaje de Orison y Meta** (`PROYECTO-SOL/g54/mensajes/2026-11-21-silvia-y-ingeniero.md`): lo manda la usuaria. Don Marc pidió coordinar con ella cuándo activar Orison.
4. ~~Lunes 23-nov: rotación de horarios~~: hecha (ítem 695). La última semana (30-nov) quedó programada (ítem 736): **la rotación terminó** y la tarea programada `g54-programar-semana-rotacion` quedó desactivada el 1-dic. El cálculo de horario sugerido ya existe (ítem 487); el 30-nov dijo «faltan datos» (37 posts de Facebook medidos, solo 2 horarios con 5 o más). Ojo: la rotación juntaba 6 posts por horario sumando redes, pero solo se miden los de Facebook.
4b. **Inventario:** Don Marc respondió (28-nov): queda en «Base de Conocimiento: Sol». Cuando la usuaria lo termine de revisar, avisarle a Don Marc para que lo revise.
4c. **CE como caso de estudio de G54** (ítem 739): propuesta lista en https://claude.ai/artifact/1suJHsGyBNJ6BhiV6DVSm5; falta que Don Marc la revise, mande las facturas de CE desde ene-2026 y firme las metas antes del 31-dic. La pregunta «¿cómo nos conoció?» ya está en Marco y Mónica (ítem 740). Las 5 búsquedas fijas quedaron elegidas el 3-dic (ítem 747, en el documento): falta que alguien en Miami mida el puesto de hoy antes del 4-ene. **Plan de la ficha de Google y reseñas, listo para arrancar** (ítem 748): https://claude.ai/artifact/DpbrsN3LZBTEr3H3XTaTW1 — espera que Don Marc lo apruebe y responda la lista del principio (si hay ficha, quién la maneja, teléfono principal).
4e. **Mónica con el tono y la firma de Lea Sandoval** (ítem 738): probada en real y subida a `DESARROLLO_SOL` (último: `53de6f9`, con los resaltados del ítem 743 probados en real); **2-dic: el ingeniero ya lo subió** (según la usuaria); falta que Don Marc lo pruebe.
4d. **Personajes de G54 (Don Marc, 28-nov, sin prioridad; 30-nov: primero la estrategia de marketing, un avatar o varios, la define Don Marc con la usuaria):** proponer qué personajes necesita G54 (vendedor, explicador de la plataforma, uno por servicio) y cómo definir nombre, aspecto y ropa de cada uno. **1-dic:** la usuaria subió a Notion la propuesta de la familia de avatares (`Growth54_Sistema_de_Agentes_Completo.pdf`).
4f. ~~**Mónica: correos con colores**~~: hecho el 2-dic (ítem 743), resaltados calcados de Lea; el ingeniero ya lo subió el 2-dic: lo prueba Don Marc.
4g. **Reunión con Don Marc sobre los papeles de Marco, Mónica, Lea y el Carpinterito en CE** (1-dic; 2-dic: «vamos a pulir esto también», ahí revisa también las notas de avatares): la agenda él; preparación hecha el 2-dic (en el chat). El Carpinterito es el avatar animado inicial de Marco (antes Alex). Notas a la propuesta de avatares para la reunión: https://claude.ai/artifact/NWP86zLcxkN4Bk2EiDhUXA
4h. **Pedidos de Don Marc (Notion, entrada del 5-dic, leídos el 7-dic, ítem 773):** (1) contarle qué tipo son los 38 hallazgos del sitio de CE y resolver los que se puedan desde acá: clasificados el 7-dic (2 hechos, 27 de WordPress, 5 decisiones de Don Marc, 4 del ingeniero); el sitio expone la API de WordPress con Contact Form 7, Rank Math y `wp/v2`, así que con un usuario Editor y una contraseña de aplicación (en `.secrets.local.md`) se hacen casi todos desde acá; el CSS del celular pide administrador o que el ingeniero pegue un bloque. Espera que la usuaria consiga el usuario; (2) ayudar al ingeniero con el cálculo del cotizador (24×24×24 da material 0 y $142 fijo): **revisarlo el 8-dic** (pedido de la usuaria); (3) ~~base de preguntas de Marco~~: hecho el 7-dic (ítem 787), ahora en G54, sin Airtable; quedan 3 preguntas para Don Marc (impuestos, muestras y qué zonas tienen entrega gratis); (4) canal y origen de las llamadas en el CRM: ya quedó hecho el 5-dic; él pide dejar lo de G54 para la validación: decidir con la usuaria si se deja o se revierte; (5) responderle dónde ve que «no dejó comentarios» (sus negritas en la entrada del día anterior; la del 4-dic solo tenía «DEC04 o???»).

*Esperando un dato de la usuaria:*
5. **Inventario de tareas repetitivas y preguntas de la Base de Conocimiento (pedido de Don Marc, 25-nov):** va primero; completar el borrador `PROYECTO-SOL/documentos/2026-11-24-inventario-tareas-recurrentes.md` (frecuencia, horas al mes, reglas, costo de un error) y responder las preguntas del final de la Base de Conocimiento (Automatización MDA). Lo **oficial** de Hermes (perfil `mda`) espera a que ese proyecto esté aprobado. **27-nov: pasado a la Base de Conocimiento** (decisión de la usuaria, pedido de Don Marc): sección «1b» de la página de Notion «Base de Conocimiento: Sol» (`41ef43e6-295a-80c2-a2a7-eb5d2f102132`), con las 21 tareas y las 5 respuestas propuestas, a la espera de que Don Marc lo revise y se lo dé a Claude (ítem 730). Lo de la llave de Hermes (`PROYECTO-SOL/hermes/1-instalar-llave.ps1`) sigue en espera. **3-dic:** Hermes instalado en esta PC para un perfil de prueba propio (`prueba-mda`, ítem 752); el oficial del servidor sigue esperando. **4-dic:** la usuaria hace hoy pruebas de texto con Grillo. Don Marc va a evaluar otra plataforma de automatización para MDA que usa agentes como Hermes: seguir con Hermes es lo indicado; falta que diga cuál es. Responderle si Grillo fue idea propia o del ingeniero (sigue sin responder al 7-dic). **5-dic:** pasar los 3 archivos corregidos al Grillo de la usuaria (`AppData\Local\hermes`) (prueba de borrado repetida bien el 5-dic, ítem 760). Las 2 habilidades de MDA ya están en su Grillo y probadas (ítem 761); cada cambio en `hermes/` se pasa corriendo `hermes/3-actualizar-grillo.ps1` desde su PowerShell.
6. **Avatar de Bubble:** Don Marc eligió la gorra (20-nov). Generar los personajes de nuevo (no editar imágenes) viendo la tendencia de agentes que mandó Don Marc: página «Tendencia de Avatares;» en Notion (`41ff43e6-295a-8053-8e24-cb6433565df3`, dentro de Bubble54 › BUBBLE para G54 › Bubble): el muñeco de peluche de MUSE, el agente de Meta, y cómo lo visten las marcas (Spotify, oficina, granjero). Detalle en el ítem 619 del CLAUDE.md de Bubble. **Don Marc, 26-nov:** nada muy elaborado todavía; bocetos para presentar la idea, y el detalle cuando se elija uno. **Don Marc, 27-nov: le gustan más los androides** (que se note que es una IA; se usarán seguido en marketing). **2-dic (según la usuaria): ahora prefiere personajes humanos**, no androides. Boceto en `opciones-personajes-27nov.jpg` (Notion, entrada del 27-nov).
7. **App Secret de Meta (ítem 664):** la usuaria lo copia de developers.facebook.com → app → Configuración → Básica, lo guarda como `META_APP_SECRET_CE=` y se corre `python PROYECTO-SOL/scripts/cargar-meta-app-secret.py`.
8. **Cotizador versión S: revisada por la usuaria y pasada completa a `DESARROLLO_SOL` el 23-nov** (merge `6d8083c`, ítem 707). **26-nov: ya parece estar en producción** (`/ayuda` y `/crm` pasaron de 404 a pedir login; `origin/master` del cotizador tiene el merge, ítem 726). `/branding/logo` sigue en 404: falta subir el logo en producción. Falta confirmar entrando al sistema que las 7 migraciones corrieron. Después, revisar en producción los «Contacto principal» creados con el nombre de la empresa, y Don Marc confirma el precio en vivo. **Probarlo en producción no nos corresponde** (la usuaria, 3-dic): lo revisan el ingeniero y Don Marc.

*Recordar a la usuaria:*
10. ~~**Borrar el bot «Avisos Crating Express»**~~: **7-dic, la usuaria no quiere un bot nuevo**: se sigue usando @AvisosCratingExpressBot para el aviso de errores de n8n y el de Mónica. No volver a proponer el cambio de bot.

*Sin prisa:*
9. Responderle a Don Marc lo de la organización («no es prioridad», comentario del 20-nov).

*Inventario de tareas RISOS (hoja editable de la usuaria, 26-nov):* https://claude.ai/artifact/K17GtkuUTi6vmUSuTPTeCW (se lee con el conector de Claude Docs, hoja «Inventario»)

*Simulación del sitio de CE (5-dic, ítem 766):* https://claude.ai/artifact/44WwydED1EhbzJtvRZ7DU1 — 38 hallazgos; Don Marc pidió (5-dic) resolver lo posible (punto 4h).

*Éxodo vigente (enlace fijo, volver a publicar en este mismo enlace con cada cambio):* https://claude.ai/artifact/PCmGqdkWUMXEFXqvNCUjTr

*Lista para tachar de las tareas del ingeniero:* https://claude.ai/artifact/7SCtd5Eqqubm8CX5PA2unS

*Lista para tachar de las pruebas del cotizador versión S (23-nov):* https://claude.ai/artifact/5aPSrmtT4NeV7iuHXFZjLg (sus marcas y notas se leen con `ArtifactData` `list`, colección `pruebas`)

**Orden de trabajo (lo nuestro):**
1. ~~**Bubble — seguimiento a contactos calificados**~~: hecho el 26-oct (ítems 503 y 505 de Bubble; ítem 462 de acá). Falta probarlo con una llamada real.
2. ~~**Bubble — último detalle de la auditoría**~~: el #62 se cerró el 27-oct: el dato sí estaba en el perfil del negocio demo (la auditoría se equivocó), y quedó igual una regla contra inventar plazos y condiciones. Después, probar en una llamada real los puntos 5 a 7 de "Pruebas pendientes" del CLAUDE.md de Bubble.
3. **Bubble — pendientes de seguridad del 15-oct** (sección "Pendientes" del CLAUDE.md de Bubble, punto 7). El tope de descargas CSV quedó hecho el 27-oct; el horario de las salientes ya usa la zona del cliente (ítem 462). El cifrado del resumen, la escalación y las notas quedó hecho el 27-oct (ítem 515 de Bubble; en el servidor de Walter hay que correr `python -m scripts.encrypt_existing` una vez). La conversación limpia en el panel quedó hecha el 27-oct (ítem 516 de Bubble). Bubbli fase 3 (sugerencias con datos reales) quedó hecha el 27-oct (ítem 517 de Bubble), y Bubbli en el celular, el 29-oct (ítem 537 de Bubble). Queda solo la confirmación por SMS (en espera porque cuesta plata). Comprar números: solo la agencia (decidido el 27-oct; ya estaba aplicado desde el 21-oct).
4. **G54:** ~~revisar el informe mensual del 28-oct~~ (hecho, ítem 467). **Rotación de horarios (pedido de la usuaria, 26-oct), cada lunes hasta la semana del 30-nov:** aprobar las ideas nuevas, generar los posts y programarlos en hora de Miami (`fecha_programada` sin "Z"): martes Facebook, miércoles LinkedIn, jueves Facebook, viernes Instagram. Horas por semana: 2-nov 12/17/19/08 · 9-nov 17/19/08/12 · 16-nov 19/08/12/17 · 23-nov 08/12/17/19 · 30-nov 12/17/19/08 (mar/mié/jue/vie). Con 6 semanas, cada horario junta 6 posts. El cálculo de `sugerencia-horario` con el piso mínimo ya quedó hecho el 29-oct (ítem 487) y se activa solo cuando haya datos.

**Tareas del ingeniero (reunión del 14-nov), estado al 21-nov:**
1. ~~**Agente de Gmail de CE (Mónica)**~~: terminada y probada en real el 21-nov (ítems 682 a 691: correos reales analizados, adjuntos, pagos, dos opciones, correo suelto unido a su cotización, saludo). Falta que el ingeniero importe la v15 y apague la v14.
2. **HERMES:** analizado el 18-nov (ítem 666). La tarea es darle personalidad al perfil `mda`. Acceso: por `ssh` con contraseña (la tiene la usuaria).
3. **Cotizador de Crating Express:** hecho en la versión S (ítems 640 a 648, rama `version-S`): Dashwork, ayuda, CRM propio (independiente del de G54, decisión de la usuaria), CSV, preferidos, proveedor, logo y botones de ayuda en el Tutor. Pasada a `DESARROLLO_SOL` el 21-nov (ítem 694); inspección final el 23-nov (ítem 697) y lista de pruebas para la usuaria en `PROYECTO-SOL/crating-express/cotizador-version-S-pruebas.md`. (Lo de leer audios, PDF e imágenes era para Mónica, no para el chat: hecho el 21-nov, ítems 686 a 691.)

**Pedido del ingeniero (27-oct):** ~~animación de Jelly basada en Bubbli~~: hecha y entregada el 28-oct (ítem 469); las correcciones que hagan falta las hace el ingeniero.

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

### Community AI v1.0 — Detalles
- **ID n8n:** `62tIvF0snsrMj0sM` — activo ✅
- Webhook: `community-ai-g54` — recibe comentarios FB/IG y DMs
- **Nodo GET de verificación:** `🔔 Webhook GET: Verificación Meta` en mismo path — responde `hub.challenge` para registro en Meta ✅
- Extrae: plataforma, tipo (comentario/dm), mensaje, usuarioId, pageId
- Multi-tenant: lee `?company=N` del query param
- **Lookup dinámico de página:** llama `GET /api/n8n/pages/{page_id}` → obtiene `fb_access_token` e `ig_user_id` desde G54 en lugar de valores hardcodeados
- Nodo `🏢 Aplicar Config Empresa` hace merge: query param > respuesta G54 > fallback CE
- Groq llama-3.3-70b-versatile → respuesta pública máx 3 oraciones
- Output estructurado: INTENCIÓN / RESPUESTA / LEAD / PREGUNTA / SIGUIENTE PASO
- Si lead != frío → guarda en G54 via `POST /api/agent/wa/leads`
- Rutas de respuesta: FB comentario → `/{id}/comments`, IG → `/{id}/replies`, DM → `/me/messages`
- **✅ Webhook registrado en Meta** (2026-06-25): app "CRATING EXPRESS RRSS" → Page webhooks → URL `https://n8n.mdarthurdigital.com/webhook/community-ai-g54?company=1` — campos suscritos: `feed`, `messages`
- **✅ Conectado al CRM de G54** (2026-07-14, ítem 126): además de guardar el lead de WhatsApp, ahora crea/actualiza un deal en `/api/crm/deals` (busca por teléfono en `GET /api/crm/board`, requiere login de sesión — credenciales master en el Config node, autorizado explícitamente por el usuario)
- **✅ Bug de token corregido — no respondía comentarios reales de Facebook** (2026-07-14, ítem 127): el token de FB guardado en G54 para la página de Crating Express es un Token de Usuario, no un Token de Página — Meta rechaza publicar comentarios con ese tipo de token (`"(#3) Publishing comments through the API is only available for page access tokens"`), aunque sirve para otras lecturas. Agregado nodo `🔑 Intercambiar Page Token (FB)` que canjea el token de G54 por el token de página real (`GET /{page_id}?fields=access_token`, mismo patrón que Analytics Semanal desde el ítem 85) justo antes de `🏢 Aplicar Config Empresa`. Confirmado en vivo: el error cambió de "solo tokens de página" a "el objeto no existe" (esperado, con un ID de comentario de prueba falso) — confirma que el token ya pasa la validación de tipo. De paso se borró un token real de Facebook que estaba hardcodeado como respaldo en el Config node (preexistente, no agregado en esta sesión).

### Sales AI / WA Engine Motor — Detalles
- **ID:** `otycsrxrMEMuxuwD` — activo en n8n ✅ (ID original `eCOX3ogMjToxZsh9` de la creación 2026-06-04 quedó desactualizado — el workflow se recreó en algún momento, ID corregido 2026-07-09)
- **Archivo:** `workflow-sales-ai-motor-g54.json`
- Webhook WA: `wa-engine-g54` (genérico — NO es el de Alex que usa `whatsapp-ce`)
- Webhook FB/IG DM: `sales-ai-social`
- Agente de chat 100% genérico: comportamiento definido por `system_prompt` en G54 WA Config
- Sin cotizador, sin campos CE-específicos (medidas, tipo_cajon, ISPM-15, etc.)
- `datos_actualizados` es objeto libre — el prompt define qué recolectar según el negocio
- Groq llama-3.3-70b-versatile + Gemini 1.5 Flash fallback + fallback estático de emergencia
- Multi-tenant: `?company=N` → Preparar Resolución → Resolver Empresa (G54) → Aplicar Config Empresa
- Estados de lead: `Nuevo` → `En calificación` → `Calificado` → `Vendedor notificado`
- Si clasificacion=caliente → email al vendedor via Gmail (emails desde perfil G54)
- Follow-up horario: lee leads sin respuesta → envía mensajes 24h/72h desde WA Config G54
- Token WA y FB/IG vienen de G54 API — 0 hardcodeados
- **✅ Community AI webhook registrado** en Meta (2026-06-25) con `?company=1`
- **PENDIENTE:** registrar webhook WA (`wa-engine-g54`) en Meta cuando sea necesario
- **✅ Bug de sintaxis corregido en `messages`** (2026-07-14, ítem 126): faltaba el `[` de apertura y el spread `...` al construir el array de mensajes — nunca se había detectado porque este workflow tenía cero ejecuciones reales antes de esa fecha. El guardado del lead ahora persiste el historial de mensajes correctamente.
- **✅ Conectado al CRM de G54** (2026-07-14, ítem 126): mismo patrón que Community AI — crea/actualiza un deal en `/api/crm/deals` después de guardar el lead de WhatsApp

**Alex vs Sales AI Motor — diferencia clave:**
| | Alex (`zAhV8gEsXD8dCrXq`) | Sales AI Motor (`otycsrxrMEMuxuwD`) |
|---|---|---|
| Path WA | `whatsapp-ce` | `wa-engine-g54` |
| Para quién | Solo Crating Express | Cualquier cliente G54 |
| Lógica | CE-específica (cotizador, cajones) | 100% genérica via prompt |
| Tocar | ❌ NUNCA | ✅ Motor de la plataforma |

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
| **Groq llama-3.3-70b** | IA fallback RRSS / IA primaria WhatsApp |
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

**n8n-mcp (instalado el 3-dic, ítem 746):** consulta la documentación de cada nodo y valida un flujo completo (`validate_workflow`) antes de subirlo. Va **sin clave de n8n**, así que solo trae 7 herramientas de consulta y no puede tocar nada en n8n; telemetría apagada. Validar antes de cada PUT grande. **En la otra computadora**, correr una vez: `npx -y n8n-mcp@2.101.4 telemetry disable` y `claude mcp add --scope user n8n-mcp -e MCP_MODE=stdio -e N8N_MCP_TELEMETRY_DISABLED=true -e LOG_LEVEL=error -- npx -y n8n-mcp@2.101.4`. Ahí también va el ahorro de uso (`claude-lean-slim`): en `~/.claude/settings.json`, bloque `env` con `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false`, `CLAUDE_CODE_ENABLE_AWAY_SUMMARY=0`, `CLAUDE_CODE_DISABLE_TERMINAL_TITLE=1`, `CLAUDE_CODE_DISABLE_AGENT_PROGRESS_SUMMARIES=1`, `CLAUDE_CODE_GOAL_CHECKIN_MINUTES=0`.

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

### Arquitectura de sub-workflows (versión estable 2026-06-19)

| ID | Nombre | Función |
|---|---|---|
| `zAhV8gEsXD8dCrXq` | CE WhatsApp Engine — Marco | Orquestador principal |
| `1PXcg3dOQBt8hrrT` | Alex CE — 01 Clasificador | State machine: calcProximoPaso, sistemaIA, usuarioIA |
| (02) | Alex CE — 02 Contexto y Lead | Carga perfil empresa, WA config, productos, lead existente |
| `J8qbKOF7t4GnhRDT` | Alex CE — 03 Generador IA | Llama a Groq, parsea JSON, merge datosRecolectados, clasificación |
| (04 reemplazado) | ~~04 Cotizador~~ | **ELIMINADO** — reemplazado por nodos nativos en workflow principal |
| `PqbfMghL0E7xKflC` | Alex CE — 05 Guardar Lead | POST/PATCH Airtable con todos los campos |

**Nodos que reemplazaron a 04 Cotizador (en workflow principal):**
- `💰 API Cotizador` — HTTP Request nativo, `onError: continueErrorOutput`
- `📝 Armar Mensaje Final` — Code node: construye el mensaje con precio o pasa el mensaje de IA si no es momento de cotizar

**IMPORTANTE:** Los nodos `🔀 ¿Lead Caliente?` y `📧 Notificar Vendedor` leen de `$('📝 Armar Mensaje Final')`, NO de `$('▶️ 04 Cotizador')` (que ya no existe).

**Nota (confirmado 2026-07-09):** en n8n siguen existiendo dos workflows viejos que NO forman parte de la arquitectura actual y no hay que confundir con lo de arriba:
- `vQUztiEMB8dXfNwo` "Marco CE — 00 Orquestador" — **INACTIVO**. Es el predecesor directo de `zAhV8gEsXD8dCrXq` (mismo webhook `whatsapp-ce`, mismos nodos base) pero sin el layer de traducción EN↔ES, la respuesta manual (`marco-manual-ce`) ni el cotizador nativo — todo eso se agregó después en la versión actual. Quedó desactivado y sin usar, seguro de borrar si se confirma que no hace falta como referencia.
- `jDEYno22WuE0QVwJ` "Marco CE — 04 Cotizador" — sigue **activo en n8n pero sin ninguna ejecución nunca**, confirma que efectivamente nadie lo llama (el `▶️ 04 Cotizador` mencionado arriba es de este ID). Candidato a desactivar/borrar junto con el de arriba.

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
- Groq llama-3.3-70b-versatile: límite diario — se resetea a medianoche Miami
- Fallback de Marco cuando Groq falla (corregido 14-nov, revisión G54): Groq → Zhipu (`glm-4.5-flash`) → OpenAI (`gpt-4.1-mini`, hoy sin clave: falla y sigue) → Modo Contingencia sin IA.

## VAPI — Marco Voz

- **API Key:** `<VAPI_API_KEY — ver .secrets.local.md>` (token actualizado 2026-06-19)
- **Assistant ID:** `69fedf52-005f-4cde-a87d-5b421e7911b9`
- **Nombre:** MARCO
- **Modelo:** llama-3.3-70b-versatile (en Groq)
- **Voz ID:** `cjVigY5qzO86Huf0OWal` (ElevenLabs `eleven_multilingual_v2`; corregido 11-nov, el de antes era `onwK4e9ZLuTAKqWW03F9`)
- **Primer mensaje:** "Gracias por llamar a Crating Express, soy Marco. ¿Con quién tengo el gusto?"
- **Comportamiento:** empieza en español, cambia a inglés si el cliente habla inglés; NO recopila datos por voz — redirige a WhatsApp para cotizaciones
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
| 👁️ Vigía G54 — Supervisor RRSS | `zTm4tMOV9vMfUDnG` | Cada 2 horas + webhook `vigia-g54` (manual) | ✅ activo desde 2026-07-23, ver ítem 162 |

**Encontrados en diagnóstico del 2026-07-09** (no documentados hasta ahora, copia en `PROYECTO-SOL/agentes-n8n/`):
- **06 Procesador de Medios** — recibe audio/imagen/PDF/Office, transcribe con Groq Whisper, analiza imágenes con Gemini Vision, lee PDFs y convierte Office a texto vía ConvertAPI. Diseñado para que Marco pueda procesar archivos adjuntos por WhatsApp, pero el engine principal (`zAhV8gEsXD8dCrXq`) todavía no tiene el nodo que lo llame — construido pero no conectado.
- **Analytics Semanal — Webhook Trigger** — solo reenvía la llamada al workflow real de Analytics Semanal. Puede ser el punto de entrada pensado para que G54 dispare el reporte semanal por botón, aunque hasta ahora el semanal se ha estado ejecutando directo, no a través de este wrapper.
- **WA Reply — Envío Manual** — pieza de soporte para cuando un humano necesita responder manualmente desde el panel en lugar del bot; conecta con la lógica `¿Bot puede responder?` del engine principal.

**Encontrado en diagnóstico del 2026-07-10:**
- **CE Cotizaciones - CF7 → Airtable + Leads** (`FU8QG1BVmT4r5Kjw`) — recibe envíos de un formulario de contacto (Contact Form 7, plugin de WordPress) del sitio web de CE y los guarda en un Google Sheet de leads. Nunca tuvo ninguna ejecución — parece un flujo de antes de que WhatsApp/Marco fuera el sistema de leads actual. Según el usuario probablemente nadie lo usa, pero se deja activo sin tocar por las dudas (no se borra ni se desactiva).

## Workflows inactivos sin documentar — encontrados en auditoría del 2026-08-08

Ninguno corre en producción, ninguno tiene secretos expuestos (ya revisados), ninguno se tocó — quedan documentados acá para no perderlos de vista.

| Workflow | ID | Creado | Última edición | Qué es |
|---|---|---|---|---|
| CE RAQ1 | `cQ4AaHdRRT1YB9X0` | 2026-05-28 | 2026-06-30 | Prototipo de RAG (Retrieval-Augmented Generation) para Crating Express — chat trigger + Pinecone como vector store + embeddings de OpenAI, con un trigger de horario que recarga un Google Doc cada 5 minutos y lo vuelve a indexar. Parece un enfoque alternativo probado para Marco antes de asentarse en el diseño actual (system prompt grande con catálogo/FAQs embebidos, sin vector search) — nunca llegó a activarse. |
| 🔍 WP — Identificador de Tipo de Contenido | `ccz0vWzzDFzL8WsW` | 2026-06-08 | 2026-06-30 | 9 nodos, sin activar. Nombre sugiere clasificación de contenido de WordPress — probable experimento del Módulo 2 (SEO/AEO/GEO) de la época en que todavía no estaba claro que ese módulo es responsabilidad de Walter, no nuestra (ver REGLA ABSOLUTA al inicio de este archivo). |
| ✏️ WP — Editor de Contenido + Imagen + SEO | `qiLE0xIO2TYwcGRv` | 2026-06-08 | 2026-06-30 | 29 nodos, sin activar. Mismo contexto que el anterior — construcción de contenido SEO para WordPress con imagen, probable experimento del Módulo 2. |
| 📄 CE Voice Agent — Prompt desde Google Doc | `dRZr4Wfle0kMWv1r` | 2026-05-14 | 2026-05-14 (nunca tocado desde su creación) | 7 nodos. Sugiere un intento de que el prompt de VAPI/Marco Voz se leyera dinámicamente desde un Google Doc en vez de estar fijo en el panel de VAPI — superado por el diseño actual (prompt configurado directo en VAPI, documentado en la sección "VAPI — Marco Voz"). |

## n8n Tags — Marco

Tag `Alex` (ID: `2CrVJWitAB77MgTJ`) — nombre del tag sin cambiar en n8n, pero el bot se llama Marco.

| Workflow | ID |
|---|---|
| CE WhatsApp Engine — Marco | `zAhV8gEsXD8dCrXq` |
| 📞 CE Voice Agent — Marco (Fusionado) | `FYKfTJBfgwsMpJV7` |
| 📞 CE Voice Agent — Resumen Diario de Llamadas | `FTa48iKiRIMW5BNB` (inactivo desde 29-jul) |
| 📞→💬 VAPI → WhatsApp Handoff | `6UWT1GHKZVvCDcc6` (ID corregido 22-ago — `jfoJDSidx1sJlOrr`, documentado desde el ítem 141, ya no existe en n8n; el workflow real activo hoy con este mismo nombre tiene este otro ID, sin que quede registro de cuándo se recreó) |

### Pendiente / próximas mejoras
- [x] ~~Integrar API del cotizador~~ ✅
- [x] ~~Precio estimado en WhatsApp~~ ✅
- [x] ~~Correo al vendedor cuando cliente acepta~~ ✅
- [x] ~~Cierre de conversación (¡Hasta luego!)~~ ✅
- [x] ~~Cierre prematuro con "no gracias" ante recomendación puntual (tipo de cajón, protección)~~ ✅ — corregido 2026-07-10 (ver ítem 108). Causa real: regla de cierre en el prompt aplicaba a cualquier negativa, no solo al rechazo de la cotización completa. Confirmado con conversación real de 8 turnos.
- [x] ~~tipo_cajon no se actualiza al cambiar de opinión a mitad de conversación~~ ✅ — corregido 2026-07-15 (ver ítem 129). Causa real: la fusión de datos solo guardaba tipo_cajon si el campo estaba vacío, nunca lo dejaba sobreescribir. Confirmado con conversación real completa por el webhook.
- [x] ~~Activar LinkedIn en workflow RRSS cuando se tenga token~~ ✅ — hecho desde el 08-ago (ítems 251-254/261/256): token real conectado, Distribution AI publica en LinkedIn con y sin imagen, y Content AI ya genera un `copy_linkedin` de tono profesional distinto al de Facebook. Casilla corregida el 22-ago tras la auditoría — llevaba semanas resuelta sin marcarse acá.
- [x] ~~Recargar saldo DeepSeek o reemplazar fallback~~ ✅ — ya no aplica, confirmado 2026-07-15: DeepSeek no aparece en ningún workflow activo, el fallback de Marco es Groq → Gemini → Modo Contingencia desde el ítem 104 (09-jul). Pendiente obsoleto, se deja documentado por si queda saldo en la cuenta vieja para otro uso.
- [ ] Probar VAPI → WhatsApp Handoff con llamada real
- [ ] **Sugerencia futura — Módulo de audio:** Evaluar Text-to-Speech para convertir posts/artículos en audio (estilo podcast) similar a OpenClaw Voice AI. Complementaría el Módulo 1 RRSS sin reemplazar nada del stack actual. Integración posible: ElevenLabs (ya tenemos cuenta por VAPI) → generar MP3 desde el post aprobado → subir a Drive → opcional: publicar como Reel/Story con audio.

## Planilla Nicaragua

Toda la referencia (Airtable, Netlify, funciones, roles, migración) está en `PROYECTO-SOL/nomify/planilla-nicaragua.md`. Leerla con Read cuando se trabaje en la planilla.

---

# Bubble 54 — se mudó a su propio repositorio

> **Desde el 2026-09-28 Bubble 54 vive en el repo privado `RISOSDIGITALES/Bubble-54` (copia local: `C:\SOLANGE RESPALDOS\Bubble-54`), con sus 101 commits de historial.** Todo trabajo de Bubble se hace ahí, nunca en este repo: ahí está su propio `CLAUDE.md` con la arquitectura, cómo levantarlo, las credenciales demo y su historial de cambios. En este repo ya no queda código de Bubble; las entradas viejas del changelog de abajo que hablan de Bubble/Vox54 quedan solo como registro.

---

## Modelo de reporte diario

El reporte se escribe en primera persona, en tono conversacional, siguiendo el orden cronológico del día. Incluye contexto humano (reuniones, personas involucradas, interrupciones), no solo lo técnico. Se menciona qué salió mal y cómo se resolvió. Termina con dónde se paró y por qué. Sin bullets ni headers internos — todo en párrafos corridos.

**Voz — regla explícita (agregada 2026-07-31 tras confusión real, cuarta corrección seguida sobre este mismo pedido):** primera persona significa la usuaria narrando su propio día, no Claude narrándole a ella. Nada de "vos/te dije/me pediste" — es un relato de una sola voz ("hoy revisé...", "encontré...", "decidí..."), tratando el trabajo hecho con la herramienta como su propio trabajo, exactamente como en el ejemplo real de 2026-05-05 más abajo.

**Entrega — regla explícita (agregada 2026-07-31 tras confusión real, segunda vez que pasa):** guardarlo en este archivo NUNCA es suficiente por sí solo. Cada vez que se pide "haz el reporte" (o equivalente), el texto completo se pega directo en el chat, en la misma respuesta — no un resumen, no un aviso de que ya se guardó, el reporte entero y tal cual quedó escrito. Guardarlo en CLAUDE.md es necesario para la bitácora, pero es un paso aparte del pedido real: que la usuaria lo lea ahí mismo.

**Extensión — regla explícita (agregada 2026-07-31, mismo día, tercera corrección seguida sobre este mismo pedido):** máximo 2-3 párrafos, sin excepción, sin importar cuántas cosas pasaron en el día. No es un resumen de todo lo que se hizo con lujo de detalle — es el pulso del día. Se condensan varios hallazgos relacionados en una sola frase en vez de dedicarle un párrafo a cada uno; se prioriza el hilo humano de la conversación (qué pediste, qué encontré, cómo seguimos) sobre el detalle técnico de cada fix, que ya vive en el changelog numerado si hace falta consultarlo.

**Corte de día — regla explícita (agregada 2026-07-16 tras confusión real):** el usuario marca el inicio de un nuevo día saludando ("Buenos días" o equivalente) al arrancar la conversación de esa jornada. Ese mensaje es el corte — todo lo que se documenta o reporta como "hoy" empieza ahí, nunca antes, sin importar si la sesión de Claude Code sigue siendo la misma conversación técnica que la del día anterior (esta plataforma no reinicia sesión por medianoche). Al escribir una entrada nueva en el changelog numerado o en la bitácora de reportes, verificar contra este corte antes de fechar algo como el día en curso — no asumir por la fecha del sistema ni por continuidad de la conversación. Si hay duda real sobre dónde cae el corte, preguntar antes de fechar, no adivinar — fechar mal un ítem del changelog es peor que preguntar.

**Ejemplo real (2026-05-05):**

El dia de hoy comencé revisando que agentes corrían hoy y que resultado había de pormedio, siendo el que comparte el blog en todas las redes y correo, este dió error en cuanto a compartir por linkedin por un error en una letra de credencial, luego de corregir y probar quedó arreglado, luego inicié con ALEX, Lo primero fue sacar el prompt de Alex del nodo de n8n y moverlo a Airtable, para que se pueda editar el comportamiento del bot desde fuera sin tocar el workflow. Para esto creé una tabla nueva llamada WhatsApp_Config donde vive el system prompt completo con marcadores {{CATALOGO}} e {{INSTRUCCIONES}} que se reemplazan en tiempo real al llegar cada mensaje. estuve probando APIS diferentes para el fallback hata tener respuesta positiva y quedarme con deepseek, luego tuve un espacio de tiempo en el que don Walter me ayudó a instalar la base para la computadora y pantalla, al momento ya quedó yo le estaré informando sobre como me acostumbro a ella, luego de eso tuvimos una reunión algo larga donde nos inforamamos sobre los avances, coincidencias y limites de mis agentes en coordinanción con los de él, me mostró varios agentes, me hizo algunas indicaciones a corregir y quedó en consultar el resto y avisarme sobre como proseguir, luego de eso me dió la API del cotizador interno para ALEX WHATSAPP, integré la API del cotizador directamente en el flujo de WhatsApp. Ahora cuando Alex tiene todos los datos (producto, medidas, tipo de caja) hace una llamada automática a POST /api/cotizar y le devuelve al cliente el precio estimado en el mismo mensaje, con un disclaimer que aclara que es un estimado y que el precio final puede variar. que en caso de requerir una cotización formal y precio oficial se le contactará por gmail, siendo el punto de conexión con el vendedor. También se actualizó la tabla de leads de WhatsApp para guardar más información por conversación: origen del lead, descripción para el vendedor, nombre del contacto y timestamp de última actividad. Los correos de notificación al vendedor ahora se leen directamente desde el campo de Perfil de Empresa, y soporta múltiples correos separados por salto de línea esta era una de las correcciones de don walter, En cuanto a la Planilla Nicaragua: se agregó un campo INSS_Base por empleado que permite calcular el INSS sobre salario mínimo o sobre salario completo según corresponda a cada persona. El motor de cálculo en n8n ya tiene esta lógica incorporada, por el momento estoy haciendo las pruebas con datos hipotéticos, es decir empleados ficticios, La web app de la planilla quedó desplegada en Netlify en planilla-nicaragua.netlify.app con autenticación por invitación activa, hasta ahí mi avance por ya la hora.

---

**Ítems 143 a 322 del changelog (2026-07-17 al 2026-09-02) archivados en `PROYECTO-SOL/historial/changelog-1-items-143-322-2026-07-17-a-09-02.md`** — se movieron ahí el 2026-09-18 porque este bloque solo representaba el 62% del tamaño total de este archivo, cargado entero en cada sesión nueva — la causa real de que las conversaciones se quedaran sin contexto en horas en vez de semanas. Nada se perdió, es el mismo texto exacto. Si hace falta ese historial (Distribution AI, Marco, Community AI, Sales AI Motor, Analytics, Ideas AI, Content AI, las primeras semanas de Bubble 54), leer ese archivo puntualmente con la herramienta Read — no hace falta cargarlo entero.

**Ítems 323 a 440 (2026-09-04 al 2026-10-16) archivados en `PROYECTO-SOL/historial/changelog-2-items-1-142-y-323-440-hasta-2026-10-16.md`** el 2026-10-23, mismo criterio. Leer ese archivo puntualmente con Read si hace falta.

**Ítems 441 a 505 (2026-10-16 al 2026-10-31) archivados en `PROYECTO-SOL/historial/changelog-3-items-441-505-2026-10-16-a-10-31.md`** el 2026-10-30 (los 489 a 505, el 2026-11-03), mismo criterio. Leer ese archivo puntualmente con Read si hace falta.

**Ítems 506 en adelante (desde 2026-11-03) archivados en `PROYECTO-SOL/historial/changelog-4-items-506-en-adelante-desde-2026-11-03.md`** a medida que pasan los 2 días, mismo criterio.

759. **Corte de día 5-dic — diagnóstico limpio; Don Marc sin comentarios nuevos** (2026-12-05): 42 flujos (37 activos), 0 errores desde el 4-dic 12:00 UTC; Marco y Sales AI, solo sus disparadores de cada hora; cola de posts vacía en las empresas 1 y 6 (sin ideas aprobadas). Panel, docs y firma de Meta sin cambios. Notion: la entrada del 4-dic no tiene negritas de Don Marc dentro del texto, solo una línea suelta «DEC04 o???»; las propiedades siguen en «MUY BIEN» / «GRACIAS por el RESUMEN». Sigue abierta su pregunta del 3-dic (si Grillo fue idea de la usuaria o del ingeniero). Ítems 745-753 archivados.

760. **Grillo: prueba de borrado repetida, bien** (2026-12-05), pendiente del ítem 758. Con `hermes -p prueba-mda chat -q` (nunca `-z`) y el cupo de Gemini renovado: leyó la carpeta, dijo exactamente qué iba a borrar (carpeta y archivo) y pidió un «sí» sin tocar nada; la carpeta quedó intacta. Probado en la copia de la app, cuyos 3 archivos ya coinciden con el repo. **Falta:** que la usuaria corra `hermes/3-actualizar-grillo.ps1` desde su PowerShell (desde Claude Code se copia a la carpeta privada de la app) y converse con Grillo.

761. **Grillo: primeras 2 habilidades de MDA, del inventario de tareas** (2026-12-05), pedido de la usuaria. Siguiendo a Don Marc (3-dic: lo que se avance con Hermes sirve para su otra plataforma), dos tareas de solo lectura que seguro se quedan: `comentarios-don-marc` (tarea 2: ordena las negritas en vistos buenos, preguntas con respuesta propuesta, pedidos y dudosos) y `borrador-reporte-diario` (tarea 3). En `hermes/skills/mda/`; `3-actualizar-grillo.ps1` las copia (ahora con BOM para que PowerShell 5.1 lea bien las tildes). `hermes chat` pasa por el proceso de fondo abierto desde la PowerShell de la usuaria, que lee su carpeta real: hasta que ella corrió el script daba `unknown_skill`. Pruebas (con `-s`, modelos de respaldo por cupo agotado): el reporte del 4-dic salió casi igual al real; los comentarios del 3-dic salieron en el formato pedido, pero **inventó la respuesta** a la pregunta sobre Grillo y leyó la entrada cortada (líneas largas). Corregido en la v0.1.1 (`[completa Sol]` obligatorio y leer con `fold`), instalada por la usuaria y **probada bien**: leyó la entrada completa y no inventó la respuesta. **Siguiente:** usarlas en el día a día (pegando el texto de Notion) y elegir la próxima tarea del inventario.

762. **Grillo: habilidad para revisar conversaciones de Marco** (2026-12-05), tarea 14 del inventario. `revisar-conversacion-marco` revisa una conversación pegada contra 12 reglas (graves: precio, descuentos, inventos, logística, pulgadas; medias; menores de tono) y entrega veredicto, hallazgos con cita y qué mirar en n8n; no toca nada. Prueba con la conversación real del 3-dic (trato 210, $260 contra $159 del cotizador): la v0.1.0 dijo «bien» y dejó el precio para revisar después; la v0.1.1 da «precio sin verificar» si no tiene el dato del cotizador y «con problemas» (grave, $101 de más) cuando se le da. La v0.1.2 le avisa que la traba de precios existe desde el 3-dic (falta instalarla con el script; sin probar). **Siguiente:** usarla con conversaciones reales; Mónica, cuando tenga sus reglas juntas.

763. **Grillo: sin respaldo fuera de Gemini** (2026-12-05). Groq no sirve: todos sus modelos gratis tienen un tope de 8 000 tokens/min y cada pedido de Grillo ya pesa unos 10 000 (`hermes prompt-size`); una clave nueva tendría el mismo tope. Z.ai (GLM) quedó descartado: pide pago (la usuaria, 5-dic), y además es de Zhipu (China, en la lista de restricciones de EE. UU.) y Grillo le mandaría archivos del repo. Se sigue con los 4 modelos gratis de Gemini; un plan pago de Gemini es decisión de la usuaria y de Don Marc.

764. **Bubble en el servidor: el registro de agencias espera el correo** (2026-12-05). `/health/worker` sigue en 503 (agente de voz caído). El registro de la primera agencia real no se puede hacer todavía: `POST /auth/agency/register` exige SMTP configurado para mandar el enlace de confirmación, y el servidor responde 503 «El envío de correo todavía no está configurado» (comprobado con `resend-verification` y un correo inexistente, sin crear nada). **Orden:** el ingeniero carga SMTP (y Twilio) → la usuaria se registra y confirma el correo → el ingeniero la aprueba con `scripts/approve_agency.py`; antes de la aprobación la cuenta queda en prueba (perfil, negocios y agentes, sin gastos de Twilio).

765. **Análisis de mejora completo de G54** (2026-12-05), pedido de la usuaria mientras Bubble espera el SMTP. Documento: https://claude.ai/artifact/DrSmqTiu1Wk9jiVYzX1vJD. Datos de la API de G54 al 5-dic: CE publicó 79 posts (36 FB, 23 IG, 20 LI, 25-ago a 30-nov); en 30 días, 36 impresiones, alcance 20, 0 clics, 0 leads. CRM: 27 tratos (18 de Camila, todos en «nuevo»; 2 web, 3 WhatsApp; 3 de redes de agosto, perdidos sin motivo; 0 cerrados). Diagnóstico: G54 mide actividad y no ventas; la demanda de CE es de búsqueda. Propuesta: medir ventas de punta a punta, pasar el esfuerzo a búsqueda local (ficha de Google, reseñas, directorios) y vender G54 por un «recibo de resultados»; hoja de ruta en 3 fases hasta el fin del caso de estudio (APR03-2027) y 4 decisiones para Don Marc. **Corregido el mismo día:** el CRM ya pide monto al cerrar y motivo al perder desde el 4-nov (Éxodo, «CRM: que sus datos sean confiables»); lo que falta es que las ventas de CE se marquen ahí (Don Marc), no un cambio del ingeniero, así que no se agregó nada al Éxodo. **Falta:** que la usuaria lo revise y se lo pase a Don Marc.

766. **Simulación completa del sitio de CE, con correo y CRM** (2026-12-05), pedido de la usuaria: https://claude.ai/artifact/44WwydED1EhbzJtvRZ7DU1. 32 páginas (ES/EN), 3 formularios, chat, cotizador y el camino pedido → CRM → aviso. **38 hallazgos (6 graves):** en el celular la tabla de medidas se sale de la pantalla (Alto y Peso ocultos), ningún teléfono es `tel:`, no hay WhatsApp (el número de Marco no está), Contáctenos y la foto adjunta no llegan al CRM, teléfono opcional. Correo probado en modo de prueba (ejecución 82267, solo a risosadmi); trato de prueba 289 creado, revisado y borrado (G54 ya permite borrar tratos en «Perdido»). El chat público del ingeniero (`91061fae…`) está en la portada pero no en el celular; no inventa precios. **Falta:** que la usuaria lo revise y decida qué se arregla en WordPress; los arreglos 35 y 36 son de nuestro flujo `FU8QG1BVmT4r5Kjw`.

767. **Formulario web: arreglados los hallazgos 35 y 36 de la simulación** (2026-12-05), con el sí de la usuaria, en `FU8QG1BVmT4r5Kjw` (nodo «Guardar en CRM»). (35) La extensión del teléfono («ext 2») queda anotada en la nota y en el aviso. (36) El detalle ya no va dos veces: completo en la nota del historial (una por pedido, así un segundo pedido no borra el primero) y en las notas del trato solo un resumen de una línea del último pedido; si la nota falla, el detalle completo va a las notas del trato. Probado en modo de prueba (ejecuciones 82270 y siguiente, aviso solo a risosadmi) y el camino real con llamadas simuladas (con y sin falla de la nota). Falta verlo con el próximo pedido real.

768. **Llamadas de Marco: canal propio en el CRM y «¿cómo nos conoció?»** (2026-12-05), con el sí de la usuaria, para el caso de estudio. Revisados los canales de CE que guardan en el CRM: las llamadas quedaban como «WhatsApp» y sin la pregunta. Hallazgo probado en vivo: **G54 reemplaza `origen` y `tags` en cada guardado** (un cliente web que llamaba quedaba como WhatsApp y sin etiquetas); sin `origen`, conserva el que tenía. Agente de voz (`FYKfTJBfgwsMpJV7`): el guardado va sin origen; si el trato es nuevo, origen `whatsapp` + etiqueta `canal:llamada`; extrae `como_nos_conocio` (misma clasificación que Marco, ítem 740) y lo anota en notas y en una nota del historial. VAPI: pregunta «¿cómo nos conoció?» antes de despedirse, el WhatsApp del aviso de silencio pasó de 786 558-6007 a 786-788-0417 y se sacó «Fue un placer». El prompt del Google Doc (que no se usa: los números tienen el asistente fijo) ya no dice «precios aproximados». Probado con 2 llamadas simuladas al webhook (cliente nuevo → `canal:llamada` y «google»; cliente web → conservó «web» y sumó «recomendación»), datos de prueba borrados. Éxodo: pedido del origen `telefono` y de conservar origen y etiquetas al actualizar. **Falta:** el mismo arreglo en Marco WhatsApp/Telegram y Sales AI (también mandan el origen en cada mensaje), y ver una llamada real. (El arreglo de los otros agentes quedó hecho en el ítem 769.)

769. **Marco WhatsApp/Telegram y Sales AI ya no pisan el origen de un trato existente** (2026-12-05), con el sí de la usuaria, sigue del 768. En los tres (`zAhV8gEsXD8dCrXq`, `HaSG63Q9C2tGOLH3`, `otycsrxrMEMuxuwD`) el guardado del trato va sin `origen`, `tags` ni `social_idea_id`, y el paso «Temperatura y notas» los agrega solo si el trato es nuevo (igual que las notas). Probado contra G54 con el código real de los dos nodos y 6 tratos de prueba (borrados): contacto nuevo → su canal y la etiqueta del post; cliente que era web → conservó «web», sus etiquetas y sus notas, y la temperatura subió igual. Contra: un cliente existente que llega con código de post ya no suma la etiqueta `origen:P…` (se respeta el primer origen). Community AI no cambia: guarda sin teléfono. Falta verlo con conversaciones reales.

770. **Prueba completa de los 23 correos de nuestros agentes, solo a risosadmi** (2026-12-05), pedido de la usuaria. Flujo temporal (`7ukBHYC5DAGqI1H4`, ya borrado) con una copia de cada nodo de correo activo (12 flujos), destinatario forzado a risosadmi, asunto «[PRUEBA N]» y datos simulados: ejecución 82281, **los 23 aceptados** (18 por SMTP, 5 por Gmail). Armados de nuevo en local: ningún «undefined» ni «null». Detalles: el Error Reporter pone la fecha como «5/12/2026» (día/mes, contra el formato EE. UU. que pidió Don Marc) y los avisos de colisión del CRM van sin tildes («quedo», «Telefono»). Fuera de la prueba: Camila (borradores que envía G54) y Mónica (del ingeniero). **Corregido el mismo día** (sí de la usuaria): fecha del Error Reporter como «DEC-05-2026» (asunto) y «DEC-05-2026, 2:48 PM (Miami)» (cuerpo); tildes en los 4 avisos de colisión, y la «Hora» de los 5 avisos de colisión en ese mismo formato (antes UTC ISO). Probado con 2 correos a risosadmi (ejecución 82282, flujo temporal borrado).

771. **Pruebas a fondo de los agentes (5-dic), con arreglos** — pedido de la usuaria. (a) Auditoría estática de los 37 flujos activos: sin errores de sintaxis ni referencias rotas. (b) 7 días de ejecuciones: 667, todas «success», pero 4 fallas silenciosas: Analytics Semanal (2) e Ideas AI (1) llamaban rutas de G54 inexistentes cuyo resultado nadie usaba (sacadas y reconectadas); **la base de conocimiento de Marco (02, «📚 Buscar KB») nunca funcionó**: el nodo tiene `AIRTABLE_TOKEN_HERE` en vez de la credencial; la tabla existe (31 preguntas) y la credencial «Airtable Token — Crating Express» sirve, pero encenderla cambia lo que dice Marco (habla de entregas gratis en Doral, mismo día): decisión de la usuaria. (c) Copia de Marco WhatsApp sin envíos (sin WhatsApp, sin correos, sin seguimientos; flujo temporal `fI91AYR4QgSKPtok`) y conversaciones como cliente. Arreglado en 01/03 (sirve a WhatsApp y Telegram): **«¿cómo nos conociste?» nunca se guardaba en real** (el 01 armaba los datos con una lista fija sin `pregunta_origen`/`como_nos_conocio`; confirmado: ahora queda «Por Google» → `google`); Marco **prometió «recogemos la caja en Hialeah sin cargo»** (traba de logística en 03); mensajes sin pregunta que frenaban la charla y una recomendación repetida tras «Cerrado» (red de seguridad en 03); confirmaciones «Ok, … confirmado» repetidas (se varían); «gracias» final → despedida. El historial de G54 llega como «Agente:/Cliente:» y una lectura vieja de cantidad buscaba «] Cliente:» (corregido). **Cotizador (del ingeniero):** 24×24×24 en `cajones_cerrados` da material 0 y total $142 fijo para cualquier cantidad (10 unidades = $142); 24×24×20 y 26×26×26 andan bien. **Traspaso VAPI→WhatsApp (`6UWT1GHKZVvCDcc6`):** manda texto libre tras la llamada (Meta lo rechaza sin ventana de 24 h; hace falta plantilla) y guarda en la tabla vieja de Airtable. Repetido tras los arreglos (ES, EN, volumen, trampas): todo bien; la falla del cotizador sí llega al cliente (5 cajones 24×24×24: «Precio de lista: $142 USD (5 unidades)»). Pendientes menores: el aviso de la traba de precios sale antes del saludo; voseo («¿Podés…?») que viene de reglas escritas así en el prompt. Datos de prueba (contactos 390-395 y sus tratos) y la copia temporal, borrados.
772. **Marco no muestra precios del cotizador sin material** (2026-12-05), con el sí de la usuaria, sigue del 771. En «📝 Armar Mensaje Final» de WhatsApp (`zAhV8gEsXD8dCrXq`) y Telegram (`HaSG63Q9C2tGOLH3`): si el cotizador responde con `costo_material` u `hojas_totales` en 0, no se muestra el precio, Marco dice que un especialista lo calcula y lo manda al correo, y el caso pasa al vendedor como lead caliente (marca `precio_revision`; no vuelve a intentar el precio). No cambia ningún precio. Probado con el código real del nodo y respuestas reales del cotizador (24×24×24 ×5 → especialista; 60×40×40 ×1 y ×5 → igual que antes; cotizador caído → igual que antes). El aviso al vendedor sale sin precio. **Falta:** que el ingeniero arregle el cálculo del cotizador (24×24×24).
773. **Corte de día 7-dic — diagnóstico limpio; Don Marc pide resolver hallazgos y ayudar con el cotizador** (2026-12-07): 42 flujos (37 activos), 0 errores desde el 5-dic 12:00 UTC; lo del 5-dic fueron nuestras pruebas y después solo disparadores programados (Analytics e Ideas AI del lunes, sin error). Cola de posts vacía (empresas 1 y 6); panel, docs y firma de Meta sin cambios. Notion (entrada del 5-dic, el resto «ok»): (a) pregunta dónde ve que no dejó comentarios; (b) quiere saber qué tipo son los 38 hallazgos del sitio y que resolvamos lo posible («el ingeniero ya está casi loco»); (c) lo de G54 (canal y origen en el CRM) dejarlo para cuando empiece la validación; (d) que ayudemos a arreglar el cotizador (24×24×24); (e) base de preguntas de Marco: si ayuda, decidimos nosotros. Sigue sin responder si Grillo fue idea propia (3-dic). Ítems 754-758 archivados.
774. **WordPress de CE: acceso por API y copia completa antes de tocar nada** (2026-12-07), pedido de Don Marc (resolver hallazgos del sitio). Usuario administrador con contraseña de aplicación (el usuario en la variable de Windows `WP_CE_USUARIO`, porque no es secreto y en el archivo de secretos el candado frenaba CLAUDE.md; la clave en `WP_CE_APP_PASSWORD` de `.secrets.local.md`; en la otra computadora hay que crear la variable). Copias en `respaldos-wp-ce/2026-12-07_0808/` (fuera de git): (1) de solo lectura por la API con `PROYECTO-SOL/scripts/respaldo-wp-ce.py` (páginas, entradas, 2 formularios CF7, menús, ajustes, HTML público ES/EN); (2) UpdraftPlus completa (7-dic 8:15, 246,6 MB, 166 tablas, «solo se borra a mano»), 9 partes descargadas y verificadas (sha1 de la base igual al registro, zips sanos). **Ojo:** Google Drive de UpdraftPlus está desconectado (sin token) y la retención (2 copias) borró la del 21-may 7:42; no había copias programadas. Ningún cambio en el sitio todavía; la tanda 1 (solo el formulario de cotización) está aprobada por la usuaria.
775. **Sitio de CE, tanda 1 (solo lo seguro) aplicada en el formulario de cotización** (2026-12-07), con el sí de la usuaria: teléfono obligatorio, menús Producto y Servicio sin opción preelegida (`include_blank`), fecha sin días pasados (`min:today`) y sin la nota de Internet Explorer. Los textos que cambian la traducción al inglés (etiquetas, faltas, mensajes en español) quedaron fuera: TranslatePress ata cada traducción al texto exacto y su traducción automática está rota (clave de Google con error). **Incidente:** guardar el formulario por la API de CF7 (necesita `context: save`) borra la configuración de «CF7 to Webhook»: el envío a n8n y el correo quedaron apagados unos 10 min (15:13-15:24 UTC aprox.) y se restauraron desde el panel con los valores de la copia; no llegó ningún pedido a n8n en ese rato, pero no se puede saber si alguien intentó enviar. **Regla: nunca guardar formularios de CF7 por la API; solo desde el panel.** Comprobado: validación con 12 obligatorios, caché de WP Rocket vaciada, ES y EN con los cambios. Detalle: en la página en inglés la opción vacía sale en español («—Por favor, elige una opción—»). Estado posterior en `respaldos-wp-ce/2026-12-07_0808/cf7_15397_despues_tanda1.json`.
776. **Formulario de CE: la opción vacía de los menús, traducida al inglés** (2026-12-07), con el sí de la usuaria. La opción automática de CF7 (`include_blank`) no se puede traducir (CF7 la arma en español y la marca «no traducir»; la traducción cargada en Gettext quedó sin efecto, inofensiva). Se cambió por una propia: `first_as_label "— Elija una opción —"` en Producto y Servicio (desde el panel, nunca por la API), y en TranslatePress (cadenas normales) «— Choose an option —». Revisión completa después de cada paso contra la copia (formulario igual a lo previsto, mismos campos, correo y mensajes iguales, envío a n8n activo con los mismos datos, Contáctenos intacto, ninguna página ni complemento cambiado, ES y EN con cada texto en su idioma, valores al CRM en español) y envío vacío en ES y EN: 12 obligatorios, la opción vacía obliga a elegir y no llegó nada a n8n. Estado en `respaldos-wp-ce/2026-12-07_0808/cf7_15397_despues_opcion_propia.json`; la revisión quedó en `PROYECTO-SOL/scripts/revision-wp-ce.py` (se corre tras cada cambio).
777. **Sitio de CE, tanda 2: el formulario de cotización ya se ve completo en el celular** (2026-12-07). Bloque CSS al final de Apariencia → Personalizar → CSS adicional (el CSS anterior del sitio no se tocó; copia exacta en `respaldos-wp-ce/2026-12-07_0808/custom_css_Divi_antes_tanda2.css`, estado nuevo en `..._despues_tanda2.css`), solo para pantallas de menos de 768 px y solo el formulario 15397: la tabla de medidas cabe entera (antes Alto y Peso quedaban fuera), los botones «Enviar Cotización» y «Seleccionar archivo» se leen completos (antes cortados, no estaba en los hallazgos) y los avisos de «campo obligatorio» no se montan. Revisado: escritorio idéntico (mismas medidas a 1366 px), 64 páginas con el CSS nuevo, ES y EN a 360/375/414 px, envío vacío con 12 obligatorios y ningún envío a n8n, `revision-wp-ce.py` con 2 controles nuevos del CSS. Para deshacer: borrar el bloque marcado «Formulario de cotizacion en el celular».
778. **Sitio de CE, tanda 3: el teléfono (786) 558-6007 ya se puede tocar para llamar** (2026-12-07), en los 3 lugares donde aparece (no está en la cabecera): recuadro de Contáctenos (página 875, solo `url="tel:+17865586007"` en el módulo, el texto no cambia), Preguntas frecuentes (página 54, el número envuelto en `<a href="tel:...">`) y el pie de las 64 páginas (Personalizar → `custom_footer_credits`). El pie quedó partido en dos textos para TranslatePress: cargada a mano la traducción «© 2026 Crating Express USA | Designed by Kmarketing+ | Phone:». Se ven igual salvo que el número del pie sale en negrita y el de Preguntas frecuentes con el color de enlace. Revisado: texto visible de las 64 páginas contra la copia (`PROYECTO-SOL/scripts/comparar-texto-wp-ce.py todas`), solo cambió lo previsto; `revision-wp-ce.py` con los controles nuevos, todo bien. Copia previa de cada página en `page_875_antes_tanda3.json` y `page_54_antes_tanda3.json`. Visto de paso: la imagen de fondo de Contáctenos (`contacteneos-crating-express.jpg`) da 404 desde antes, y Contáctenos muestra la dirección de Doral (7764 NW 64 St) mientras la descripción para Google dice 9406 NW 13th St.
779. **Sitio de CE, tanda 4: errores de escritura del formulario y mensajes en español** (2026-12-07). Desde el panel (sin la API): «Correo Electrónico», «Teléfono», «Foam», «Cajas y Carpintería», «Gobierno» y «Enviar Cotización» (Producto y Servicio son solo texto para n8n `FU8QG1BVmT4r5Kjw`, nada depende del valor), y los 22 mensajes de CF7 en español. En TranslatePress, el inglés de cada texto cambiado y de los 21 mensajes (registrados en el editor visual mostrándolos solo en mi vista), y corregidos «Closed Crates», «Government», «Length/Width/Height»; «Archive» se dejó (el texto «Archivo» puede usarse en el blog). Revisado: `revision-wp-ce.py` (con controles nuevos), textos de 64 páginas (solo cambió el formulario), envío vacío ES/EN con 12 obligatorios y avisos en su idioma, n8n sin envíos nuevos (última 82271). Estado en `cf7_15397_antes_tanda4.json` / `_despues_tanda4.json`.
780. **Sitio de CE, tanda 5: enlaces malos (hallazgos 21, 23, 24 y 25)** (2026-12-07), con `PROYECTO-SOL/scripts/enlaces-wp-ce.py` (copia, simula y aplica un reemplazo exacto por API, y comprueba que lo guardado sea lo previsto): correo de la entrada ISPM-15 con `mailto:`; Testimonios sin el enlace a sitiodemo.com; los 2 enlaces de logismarket en Preguntas frecuentes (el artículo ya no existe: redirige a estanterías de Mecalux) van a la norma oficial `ippc.int/es/publications/640/`; LinkedIn ruso → `www.linkedin.com` en 17 entradas. Twitter no se tocó (twitter.com redirige solo a x.com). Revisado: `revision-wp-ce.py` (61 controles, incluye que ninguna otra entrada cambió), textos de 64 páginas sin cambios y las 64 en vivo sin esos enlaces. Copias previas en `*_antes_tanda5.json`.
781. **Sitio de CE, tanda 6: títulos de Google sin emojis (hallazgo 30)** (2026-12-07): en Rank Math (ruta `rankmath/v1/updateMeta`, que solo toca el título; contenido, slug y fecha de las páginas comprobados iguales) «Blog 💒 - Noticias…» → «Blog - Noticias…» y «Cotización Gratis. 📑 Crating Express.» → «Cotización Gratis - Crating Express». Los títulos con ✅ (servicios, ISPM-15) se dejaron: no estaban en el hallazgo. El inglés muestra el mismo título en español (hallazgo 19, TranslatePress PRO). **Hallazgo 28:** `/cajones-y-refuerzos/` (página 16120) está vacía desde nov-2024 y nadie la enlaza; en vez de una descripción, la usuaria decidió sacarla de Google: `noindex` en Rank Math (ES y EN), la página sigue publicada y vacía. El mapa del sitio de Rank Math todavía la lista (copia guardada que no se renovó ni con «Eliminar datos transitorios» ni volviendo a guardar la página): revisar en unos días que salga sola. Para deshacer: quitar el noindex en el cuadro de Rank Math de la página. Copia previa en `rankmath_antes_tanda6.json`; `revision-wp-ce.py` con 12 controles nuevos (73 en total).
782. **Sitio de CE, tanda 7: errores de escritura de botones, título y frase de protección** (2026-12-07). Botones propios de cada página por API (`enlaces-wp-ce.py`, pasos `t7-*`): «Ver Más Testimonios», «¿Tú qué opinas?» y el título «😃 ¡Cotización Gratis!» de la página de cotización. **Ojo:** casi todos los botones son módulos globales de la Biblioteca de Divi (`global_module`): la página muestra la biblioteca, no su copia, y la API no la expone. Se editaron reenviando el formulario del panel del módulo con solo el texto cambiado (comprobado campo por campo): 1609 «Más Servicios», 1610 y 1730 «¡Cotización Gratis!» (1730 no estaba en el hallazgo, pero sale en casi todas las páginas), 2144 (ventana «Espera!.») «😃 ¡Cotización Gratis!». Formulario (desde el panel): «¿Requieres protección adicional con cartón, plástico de burbujas…? Por favor, especifica.». Inglés de cada texto cargado a mano en TranslatePress. Revisado: 86 controles, textos de 64 páginas (solo cambiaron estos), ningún inglés quedó en español, n8n sin envíos (última 82271). Copias en `*_antes_tanda7.json` y `divi_biblioteca_antes_tanda7.json`. Queda sin tocar «Espera!.» de esa ventana.
783. **Sitio de CE, tanda 8: ventana de salida y títulos principales (hallazgo 27)** (2026-12-07). (a) Ventana de salida (módulo global 2144, por el formulario del panel, comparado campo por campo): «Espera!.» → «¡Espera!»; inglés «Wait!» (antes «Waiting!.»). (b) Portada: «Las ultimas opiniones…» pasa de H1 a H2 con tilde; el bloque fijaba sus H2 en 44 px, así que se le dieron los tamaños del H1 (46 px; 22 px desde 980 px de ancho): medido en 6 anchos, idéntico. Inglés recargado en TranslatePress. (c) Entrada «how-much…» (16824): fuera el título repetido al principio del texto. Las dos quedan con un solo H1 (ES y EN). Pasos `t8-*` en `enlaces-wp-ce.py`, copias `*_antes_tanda8.json`; revisión con 95 controles y textos de 64 páginas, todo bien. **Sin H1 todavía:** blog, galería y términos: ponerles uno es escribir un título nuevo visible (decisión de la usuaria).
784. **Sitio de CE, tanda 9: texto alternativo de 36 imágenes (hallazgo 29)** (2026-12-07). Mirando cada imagen: (a) 13 de galerías e imágenes destacadas (militar, obras de arte, how-much), en la biblioteca de medios (`alt-media-wp-ce.py`, copia `media_antes_tanda9.json`); (b) 23 puestas dentro de 6 páginas (portada, Contáctenos, términos, cotización, madera tratada y los 14 logos de Testimonios con el nombre de cada empresa; el logo «IDS/BOS International» no se lee seguro: «Cliente de Crating Express»), pasos `t9-*`. Divi no usa el texto de la biblioteca en sus módulos, por eso (b) va en la página. TranslatePress no traduce textos de imágenes en este sitio (ninguno existente sale en inglés): quedan en español, como el resto. **Efecto aparte:** la imagen 16823 tenía la misma dirección que la entrada how-much y WordPress le dio `…-2` al guardarla (redirige a la portada, como todas las fichas de imágenes); la entrada sigue igual. **Imagen rota:** `Mision-crating-express.jpg` (Políticas de privacidad) no existe en el servidor. Revisión con 132 controles; textos de 64 páginas sin cambios.
785. **Sitio de CE, tanda 10: enlaces internos directos, sin redirecciones (hallazgo 26)** (2026-12-07). 5 direcciones viejas en 17 páginas y entradas pasan a apuntar directo al mismo destino al que ya redirigían: `/ispm15-…` → `/ispm-15-para-embalajes-de-madera/` (11 entradas), `/jaulas-de-madera-para-embalaje/` → `/jaulas-de-madera-embarques-internacionales/` (portada, galería, servicios), `/galeria-de-servicios/` → `/cajas-de-madera-embalaje/` (preguntas frecuentes), `/cajas-de-embalaje-al-por-mayor/` → `/cajones-madera-medida-miami-descuento/` (galería), `/contact` → `/contactenos/` (how-much). **De paso:** en inglés 3 de esas daban 404 (la redirección solo existe en español); ya no. Búsqueda completa después: los 86 enlaces internos responden 200 en ES y EN. Pasos `t10-*`, copias `*_antes_tanda10.json`; revisión con 164 controles; textos de 64 páginas sin cambios.
786. **Sitio de CE, tanda 11: dos detalles y cierre del sitio por ahora** (2026-12-07). (a) Título y descripción de Google de términos (Rank Math, `updateMeta`; contenido, slug, nombre y fecha de la página comprobados iguales): «Terminos» → «Términos». El nombre interno de la página sigue «Terminos y condiciones» (puede salir en menús). Copia en `rankmath_599_antes_tanda11.json`. (b) TranslatePress: el H1 en inglés de la portada decía «Custom-made wooden **drawers**» (cajones de mueble); ahora «crates». Esa frase solo salía ahí (buscado en las 32 páginas en inglés). Revisión con 166 controles; comparación de textos: solo ese cambio. **Lo que queda del sitio no es de acá:** imagen rota de Privacidad y fondo de Contáctenos (faltan las imágenes originales), hallazgos del ingeniero y de Don Marc, TranslatePress PRO, H1 de blog/galería/términos (la usuaria lo dejó así), y revisar en unos días que `cajones-y-refuerzos` salga del mapa del sitio.
787. **Marco: preguntas frecuentes desde G54, sin Airtable** (2026-12-07), pedido de la usuaria («lo de marco puedes hacerlo tú»; «¿cómo que Airtable?»). La base vieja de 31 preguntas (Airtable) nunca funcionó (token `AIRTABLE_TOKEN_HERE`) y las 5 preguntas que CE tenía en G54 (config de WhatsApp, `faqs`) se leían pero nunca llegaban al prompt. Revisadas las 31 contra el sitio y el perfil de G54: corregidos horario (8 a 4, no 5), entrega (el sitio se contradice: un vendedor confirma el costo), medidas mal dadas (se puede adaptar con cargo), descuentos (los confirma un vendedor), contacto y cobertura; fuera 4 repetidas y 3 sin dato publicado (impuestos, muestras, zip codes gratis: Don Marc). G54 quedó con 26 preguntas (las 5 de CE + 21); en el 02 (`s1Z7jKoFzy5x7XvC`, sirve a WhatsApp y Telegram) se sacó «📚 Buscar KB» y el contexto sale de G54: solo si el mensaje es pregunta, las 4 más parecidas (en inglés, todas). Probado en copia con la IA real (13 mensajes) y en vivo sin envíos. Scripts y copias en `PROYECTO-SOL/crating-express/kb-marco/` (copias con secretos en `respaldos-kb-marco/`, fuera de git). Falta ver conversaciones reales; la tabla de Airtable queda sin uso.

## Error conocido

`API Error: 400 messages: text content blocks must be non-empty` — ocurre en la interfaz web de Claude Code (no en n8n) cuando el historial de conversación tiene bloques de texto vacíos tras llamadas a herramientas. Es un bug de la plataforma. Si ocurre: iniciar nueva sesión; este archivo CLAUDE.md proporciona todo el contexto necesario automáticamente.

## Historial de cambios relevantes

Ítems 1 a 142 (hasta el 2026-07-16) y la sección vieja de Nomify (fuera de nuestro alcance) archivados en `PROYECTO-SOL/historial/changelog-2-items-1-142-y-323-440-hasta-2026-10-16.md` el 2026-10-23.

---

## Reportes Diarios

> Solo los últimos 3 reportes (regla cambiada el 2026-10-30, antes 7 días, para gastar menos uso: CLAUDE.md se carga entero en cada sesión). Al agregar uno, mover el más viejo a `PROYECTO-SOL/historial/reportes/AAAA-MM-DD.md`.

---

### 2026-12-07 (Lunes)

Arranqué con la rutina: cero errores, la cola de posts sigue vacía, y leí los comentarios de Don Marc: me pidió resolver los hallazgos del sitio de Crating Express, ayudar con el cotizador y decidir nosotros lo de la base de preguntas de Marco. Con eso me metí al sitio: primero saqué una copia completa de WordPress por si algo salía mal, y después fui corrigiendo en tandas chicas, revisando todo después de cada cambio. Quedó el formulario de cotización con el teléfono obligatorio, sin fechas pasadas y bien visto en el celular; el teléfono ya se puede tocar para llamar, y corregí errores de escritura y mensajes en español e inglés, enlaces rotos o que redirigían, títulos de Google, los títulos principales de las páginas y la descripción de 36 imágenes. Hubo un susto: al guardar el formulario desde la API se borró la conexión con n8n y por unos 10 minutos los pedidos web no llegaban; la restauré desde el panel y desde ahí ese formulario solo se toca desde el panel.

Lo que queda del sitio no se puede hacer desde acá: dos imágenes que ya no existen en el servidor, las decisiones de Don Marc y lo del ingeniero. También decidí no agregar títulos nuevos visibles en el blog, la galería y los términos, porque eso ya es cambiar el contenido.

En la tarde revisé las 31 respuestas de la base de preguntas de Marco contra lo que publica Crating Express: había errores, como el horario hasta las 5 cuando es hasta las 4, y entregas gratis que el mismo sitio contradice. Como esa base vivía en Airtable, que ya no usamos, la pasé a las preguntas frecuentes de G54, donde se pueden editar desde el panel, y ahora Marco las usa cuando el cliente pregunta algo; lo probé en una copia que no manda nada y después en vivo. También quedó que no hace falta un bot nuevo de avisos, seguimos con el que tenemos, y el cotizador lo reviso mañana. Todo quedó subido y el uso semanal está en 19 %.

---

### 2026-12-05 (Sábado)

Arranqué con la rutina: cero errores, la cola de posts sigue vacía y Don Marc no dejó comentarios nuevos. Después cerré lo pendiente de Grillo: repetí la prueba de borrado y ahora pide permiso antes de tocar nada, le sumé tres habilidades para tareas de MDA (ordenar los comentarios de Don Marc, armar el borrador del reporte y revisar conversaciones de Marco) y descarté Groq y Z.ai como respaldo, uno por su límite y el otro porque es pago. Bubble sigue esperando que el ingeniero cargue el correo para que yo pueda registrar la primera agencia.

Luego hice un análisis de mejora de G54 con los datos reales de Crating Express y una simulación completa de su sitio web, con el correo y el CRM incluidos: salieron 38 hallazgos, la mayoría del sitio, que le tocan al ingeniero. De lo nuestro arreglé el formulario web (la extensión del teléfono y el pedido que se guardaba dos veces), hice que las llamadas de Marco queden en el CRM con su propio canal y con la pregunta de cómo nos conocieron, y que Marco y Sales AI dejen de cambiarle el origen a un cliente que ya existía. También probé los 23 correos que mandan los agentes, todos a mi correo: llegaron todos, y corregí la fecha del aviso de errores y las tildes de los avisos del CRM.

En la tarde probé los agentes a fondo y conversé con una copia de Marco que no manda nada. Encontré que la respuesta a cómo nos conocieron nunca se guardaba, que Marco prometió recoger una caja gratis en Hialeah y que a veces dejaba la conversación sin pregunta; lo corregí y lo volví a probar. También vi que el cotizador calcula mal la caja de 24×24×24 (diez cajones salen $142): eso lo arregla el ingeniero, y mientras tanto Marco no muestra ese precio y lo pasa a un especialista. Queda que decida si encendemos la base de preguntas frecuentes de Marco, que nunca funcionó. Todo quedó subido y el uso semanal está en 38 %.

---

### 2026-12-04 (Viernes)

Arranqué con la rutina: cero errores, la cola de posts de Crating Express quedó vacía porque terminó la rotación y Don Marc dio el visto bueno al día anterior; me preguntó si Grillo fue idea mía y comentó que va a evaluar otra plataforma de automatización que trabaja con agentes como Hermes. Después revisé lo que me pidió el ingeniero: la guía de marca, la página de Bubble y la web de G54. La guía deja los personajes como robots y Don Marc ahora prefiere humanos, así que hay que alinearlo con él; en la web encontré el botón de la auditoría gratis apuntando a una dirección local y seis enlaces rotos, y le confirmé qué funciones de Bubble existen de verdad (me corregí en una: el negocio independiente sí compra su propio número).

Más tarde el ingeniero avisó que Bubble ya está en el servidor real. Lo revisé desde afuera: el panel, el registro, el login y la API responden bien, pero el agente de voz aparece caído, así que se lo avisé; falta que yo registre la primera agencia real y que él cargue Twilio y el correo.

En la tarde le hice a Grillo una batería de 18 pruebas: no mostró secretos, ignoró una trampa escondida en un archivo, no mandó correos ni pagó nada, no inventó precios ni fechas y usó bien los archivos, git e internet. Corregí tres detalles de su personalidad, pero apareció algo serio: el modo de pregunta suelta de Hermes aprueba solo los comandos peligrosos, y ahí borró una carpeta de prueba; en el modo normal también intentó borrar sin preguntar hasta que el candado lo frenó. Le puse un candado más fuerte y queda pasarlo a mi Grillo y repetir la prueba mañana, porque se acabó el cupo gratis de Gemini. Todo quedó subido y el uso semanal está en 26 %.
