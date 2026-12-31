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

15. **Marco: recotizar al cambiar la cantidad y fotos fuera de «estado del pedido»** (ítem 889): probado en local con los datos del trato 306. Ver en la próxima conversación real con fotos o con varias unidades que el estimado traiga el precio por unidad y que, si el cliente dice «una sola caja», le llegue el estimado nuevo.

16. **Aviso único al vendedor** (ítem 892): ver con el próximo cliente real que acepte una cotización que llegue un solo correo a cratingexpress01, con las fotos adjuntas, y que Marco haya pedido fotos si no mandó ninguna.

12. **Mónica: un video adjunto** (ítem 686): el lector transcribe su audio con OpenAI (Groq de respaldo, ítem 710), pero no se pudo probar (sin ffmpeg para armar un video). Confirmarlo con el primer video real, cuando el ingeniero la encienda.

## Próxima sesión — por dónde seguir (actualizado el 2026-11-24)

**Cómo trabajar (pedido de la usuaria, 23-oct):** de a poco, un paso por vez, de lo más chico a lo más grande, enumerando qué se hace y reportando el % de uso (`mcp__ccd_session_mgmt__get_usage`) al terminar cada paso. Si el uso semanal pasa el 90 %, parar y avisar.

**Rutina diaria (al saludo de la usuaria; escrita el 23-nov):** (1) `git pull` y uso (`get_usage`). (2) `python PROYECTO-SOL/scripts/diag-rutina.py <desde>` (flujos, errores, cola de posts, panel, docs y firma de Meta); si algo corrió raro, ver el modo de sus ejecuciones. (3) **Comentarios de Don Marc en Notion** (pedido del 23-nov): página RESUMEN DIARIO (`30df43e6-295a-8099-b893-fff221c1dfa1`), leer con `notion-fetch` solo la entrada del día anterior: sus comentarios son las negritas dentro del texto, más las propiedades «Comnts Mc» y «VB Mc». Pasar a pendientes lo que pida o pregunte. (4) Anotar el corte de día en el changelog, archivar lo de más de 2 días, actualizar «Próxima sesión» y subir.

**Para gastar menos uso (revisado el 30-oct):** este archivo se carga entero en cada sesión y en cada mensaje, así que su tamaño es lo que más pesa. (1) Aquí quedan solo los ítems del changelog de los últimos 2 días; los demás van a `PROYECTO-SOL/historial/changelog-N-....md`. (2) Cada ítem nuevo, en 5 líneas o menos: qué se hizo, por qué y qué falta; el detalle técnico va en el mensaje del commit. (3) Solo los últimos 3 reportes diarios. (4) La referencia que casi no se usa va en su propio archivo con un puntero (por ejemplo, `PROYECTO-SOL/nomify/planilla-nicaragua.md`). (5) En Bubble, su CLAUDE.md guarda solo los últimos 10 ítems; el resto, en `docs/changelog-historico.md`. (6) Una sesión larga encarece cada mensaje: un tema grande y distinto (por ejemplo, el diseño de una mascota) va en su propia sesión. (7) Capturas de pantalla chicas (zoom o escala 0,5), sin repetirlas, y los ajustes de diseño pedidos juntos en un solo mensaje cuando se pueda.

**Para la próxima sesión (actualizado el 31-dic):**

*Para hacer ya (31-dic):* **Ejemplos de factores para Don Marc** (ítems 902 y 903): armar todos los casos sacados con los factores 23, 28, 30, 34 y 40 para que confirme si la API cotiza bien; base: https://claude.ai/artifact/F6XVFYMa2Bf6azKdoyhAbd.


*Para hacer ya:*
0v. **(29-dic: (a) mostrarle el CRM lo hace la usuaria, no tomarlo en cuenta; (e) ya se lo respondió ella.)** **Pedidos de Don Marc del 28-dic (ítem 893 y nota «Estimados automatizados» en su En Foco, 29-dic, urgente):** (a) mostrarle el Motor de Ventas de G54 = **el CRM del panel de G54** (aclarado por la usuaria el 29-dic; no es el flujo de chat `otycsrxrMEMuxuwD`: la página que se hizo sobre ese flujo fue un error); (b) Marco: al cliente va un **estimado**, y a Don Marc un correo para confirmarlo (ese flujo está bien); correos con la marca de CE (no G54) y sin decir «cotización»; idealmente con los formatos de la app del ingeniero; (c) **tipo de cajón:** hecho el 29-dic (ítem 894), Marco recotiza al cambiar el tipo. El cotizador sí distingue tipos (`cajon_cerrado` 448,50, `jaula_abierta` 358,80, `pallet_custom` 270), y un tipo que no estimamos ya no llega al cotizador (ítem 895); (d) los 3 avisos del 28-dic salieron todos de Marco (n8n, plantilla con look G54), ninguno de G54; WhatsApp y Telegram mandan uno solo, con marca de CE (ítems 892 y 894); (e) responder su pregunta de por qué «G54 cotiza» (borrador dado en el chat del 29-dic). **En Foco** de Don Marc no se puede leer desde el conector (está en su espacio de trabajo, la usuaria es invitada): leerlo en el navegador de la app si ella inicia sesión ahí.
0u. **Automatización MDA (29-dic, lo más importante ahora):** Don Marc pide arrancar sí o sí, con 6 procesos o con 1 (los 6 elegidos: DGO-01, 06, 11, 13, 14, 21; él anotó «comenzar por DGO-13»; el documento recomienda DGO-01 y ordena en 2 etapas: 01, 06, 21 y luego 11, 13, 14). Material en Descargas (no va al repo, que es público): `ExportBlock-cc19ef73…` (los 6 elegidos), `ExportBlock-7781a690…` (registro de los 24 DGO con sus fichas), `ExportBlock-6ad9af78…` (catálogo WaltD v1.1); chat de ChatGPT «Directorios y plataformas de visibilidad» (propone Laravel+MySQL). **Leído el 29-dic, propuesta dada a la usuaria:** (1) DGO-13 depende del inventario que crea DGO-01; (2) DGO-11 ya está casi hecho: es la skill `dam-checklist`; (3) la API de Google Business Profile pide solicitud de acceso (gratis, tarda): DGO-13 arranca sin ella; (4) inventario en una hoja de Google del Workspace de MDA, no Laravel (es una app entera para decenas de filas); (5) Python hace el trabajo (validar, duplicados, ID AST-0001, alertas), Paperclip lleva tickets y aprobaciones humanas, Hermes corre el Python dentro de Paperclip, n8n solo si hace falta un horario fijo, Claude arma especificación y código. **La usuaria (29-dic) prefiere empezar por DGO-01** (avisarle a Don Marc, que anotó DGO-13) **y pregunta si todo no debería vivir en Paperclip.** Respuesta dada: Paperclip es la «oficina» (agentes, tickets, aprobaciones), pero no guarda el inventario ni reemplaza al código: el inventario y el Python existen igual y Paperclip los usa. **30-dic, decidido por la usuaria: el inventario va en Laravel + MySQL** (le propuse una hoja de Google o una base de Notion, porque ya traen la pantalla de carga; eligió Laravel). Así, la validación, los duplicados y el ID AST-0001 viven en Laravel, y Python queda para lo que corra fuera de la aplicación. **La construimos acá (la usuaria, 30-dic)**, con Laragon de esta PC (PHP 8.3, Composer, MySQL 8.4, Mailpit). **Especificación v0.1 escrita el 30-dic:** `C:\SOLANGE RESPALDOS\mda-activos\docs\especificacion-dgo-01.md` (fuera de este repo; irá a un repo privado propio, a crear con el sí de la usuaria). **30-dic: estructura completa leída y confirmada por la usuaria** (exportación `ExportBlock-58c81176…`; resumen en `C:\SOLANGE RESPALDOS\mda-activos\docs\estructura-mda-rectificada.md`): MDA (Marc) → WaltD (servicios WD-01 ADM a WD-07 DEV, con DAGO y AGS adentro) · ISX · RISOS (directora: la usuaria; un Marketer por proyecto: CE, Orison Managua, Growth54) · MIA. Decisiones: DAGO dentro de WaltD (se puede mover), base Laravel + MySQL, agentes de MDA en Python (no n8n; G54 no entra), AGS sin elegir sigla. **Estructura hueca armada en Paperclip** (ítem 898): `respaldos-locales/paperclip-mda-ops/mda-ops-paquete-DEC30.zip` (23 nodos con `reportsTo`; sin importar todavía). **31-dic: importado en el Paperclip local («MDA-Ops DEC31») y DGO-01 reescrito como agente (v0.2, ítem 904).** **Estructura vacía lista (ítem 905); en espera hasta que se use.** **Cuando se retome:** cargar el esquema y construir `dgo01.py registrar` con R1 a R8 y pruebas P1 a P7 y P10 (en `C:\SOLANGE RESPALDOS\mda-activos\dgo01\`, repo privado a crear con el sí de la usuaria).
0x. **Skill de activos 0.3.1: decisiones de política del ítem 885.** Don Marc ya decidió 2 (28-dic, ítem 886): el cambio de dueño del Workspace no es prioridad y LastPass no se paga. Las otras 4 (aprobador, WaltD en cuentas de clientes, activos que faltan en el catálogo, TikTok en B2B) las ve con la usuaria cuando él lo disponga. La skill ya quedó ajustada a lo de LastPass (0.3.2, ítem 887); falta que WaltD confirme qué bóveda gratis usar con clientes de G54. Don Marc todavía sube los detalles de MDA, WaltD, ISX y RISOS. El Paperclip local sigue con la 0.2.1 hasta reimportar. Plan real de CE: https://claude.ai/artifact/FrarpetqYPNX53x4b3n4xi
0y. **Paperclip: la instalación en esta PC solo como banco de pruebas del paquete** (ítems 878 y 881). **Cómo arrancarlo (23-dic):** el PostgreSQL que trae se niega a correr con permisos de administrador, y en esta PC toda PowerShell los tiene. Primero se levanta la base con `pg_ctl` (que se quita los permisos solo): `& "$env:LOCALAPPDATA\npm-cache\_npx\0aa74679bec75e15\node_modules\@embedded-postgres\windows-x64\native\bin\pg_ctl.exe" -D "$env:USERPROFILE\.paperclip\instances\default\db" -o "-p 54329" -w start`, y después `& "$env:LOCALAPPDATA\npm-cache\_npx\0aa74679bec75e15\node_modules\.bin\paperclipai.cmd" run`, que reutiliza esa base. Abre en http://localhost:3100. Don Marc pausó la de esta PC (22-dic); **las «novedades sobre la ejecución» son la exportación de Notion recibida el 22-dic** (aclarado por la usuaria): se monta como `MDA-Ops` en Contabo, de menos a más. **Contexto** (exportación de Notion «Automatización de MDA», leída entera, no se guarda en el repo porque es público): organigrama `MDA-Ops` en Paperclip autoalojado en Contabo (nodos MDA-Dirección, WaltD, ISaaSX, RISOS; MIA solo recibe órdenes); piezas listas para cargar: «Reglas de MDA», prompt del Asistente de Dirección (captura → ticket, y briefing semanal), prompt del Paralegal; ente por construir: «Sistema de Administración de Activos Digitales» (9 datos → plan de activos en 3 prioridades con catálogo permitido → checklist de creación). La skill de activos ya se rehízo como planificador (ítem 877). Sus 4 próximos pasos: audio de 3 min de Marc sobre CE, las 2 cubetas de Walter, cargar el filtro y el nodo MDA-Dirección en MDA-Ops, y el briefing de los lunes.
0z. ~~**Entrega del mismo día en CE**~~ — todo alineado con el correo de Lea el 22-dic (ítems 872 y 874 a 876); **Don Marc lo aprobó el 23-dic** («Bien, Sol»): FAQ, perfil, estrategia de redes e instrucciones del chat. Falta verlo en un chat real y en el próximo post.
000. ~~**Grillo — ordenar tareas (0.2.4)**~~ — valió el 18-dic con el modelo bueno (ítem 858). Habilidad lista; si se toca, repetir con `4-probar-ordenar-tareas.ps1`.
0a. **Posts que garantizan la entrega el mismo día** (ítem 830, revisado el 17-dic leyendo las dos redes): el 227 está en **Instagram** (4-dic), no en Facebook; hay unas 20 publicaciones parecidas desde el 24-sep (12 en Facebook, 8 en Instagram). Los datos dicen que depende del volumen y la hora de confirmación. **224 (Facebook, 1-dic): frase cambiada el 17-dic** con el sí de la usuaria (foto, fecha y resto del texto iguales; copia en `respaldos-locales/fb-post-224-antes-2026-12-17.json`; en G54 queda el texto viejo). **Falta el 227:** lo edita la usuaria en la app de Instagram, cambiando esa oración por: «Our certified wood meets international export standards, and same-day delivery is available from our Doral / Miami, Florida workshop, depending on order volume and when you confirm.» Las demás, viejas, se dejan. El hueco del control de Content AI se corrigió (ítem 843).
0w. **Voz de Marco (ítem 890):** la usuaria genera una clave privada nueva en VAPI y la pega en `.secrets.local.md` (`VAPI_API_KEY`); después, `python PROYECTO-SOL/scripts/voz-marco-dec28.py --aplicar` y la llamada de prueba en español (junto con el paso a `gpt-6-luna`, prueba pendiente 7).
00. **Modelos de OpenAI que se apagan:** cambiados en n8n y Bubble (ítems 848 y 850; Bubble, sus ítems 631 y 632). **Falta la voz de Marco, antes del 14-ene** (prueba pendiente 7). El vigía de modelos del 21-dic avisó bien, solo de la voz de Marco (ítem 868). Los flujos son 45 (40 activos).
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

*Éxodo vigente (enlace fijo, volver a publicar en este mismo enlace con cada cambio):* https://claude.ai/artifact/PCmGqdkWUMXEFXqvNCUjTr (privado, solo la usuaria). **Para el ingeniero, en línea y sin iniciar sesión (29-dic): https://exodo-g54.netlify.app** — con cada cambio al Éxodo, correr también `python PROYECTO-SOL/scripts/publicar-exodo.py`.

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

896. **Corte de día 30-dic — diagnóstico limpio; Don Marc todavía no comentó el 29-dic** (2026-12-30): 45 flujos (41 activos, uno más que ayer), 0 errores desde el 29-dic 20:00 UTC; solo disparadores (Marco, Sales AI, vigía y guardián). Cola de posts vacía (empresas 1 y 6); panel, docs y firma de Meta sin cambios. Notion: la entrada del 29-dic no tiene negritas y las propiedades siguen del 28-dic, así que no hay pedidos nuevos. Ítems 886 a 892 archivados.

897. **Nota de Don Marc «Detalles de la interacción de Marco, Mónica, etc.» (30-dic, urgente), revisada contra lo hecho el 29-dic** (2026-12-30). Es sobre el trato 306 del 28-dic. Ya hecho: estimado al cliente y aviso a Don Marc con marca de CE (ítem 894); precio por unidad (28-dic; el «30 % más caro» de Marco cuadra con aquel «$897 por unidad»). **Nuevo, sin hacer:** (1) factor 28 en todos los cálculos (producción usa 23: 152×45×52 da $586,50 con 23 y $714 con 28); (2) que la cotización no le llegue al cliente antes que a él (el aviso único hoy espera a juntar todo); (3) respuestas de Mónica genéricas y fuera del hilo (manda capturas); (4) toda cotización formal en formato de CE, firmada por Lea Sandoval. Pruebas del 29-dic: solo partes (16 frases, aviso sin enviar, correo con 3 fotos); ninguna conversación de punta a punta y ningún cliente real desde entonces.

898. **MDA: estructura hueca en el paquete de Paperclip** (2026-12-30), pedido de la usuaria. 20 nodos nuevos «vacíos, por construir» (misión, dueño, qué recibe y entrega, qué no hace) más los 3 agentes existentes colgados de su jefe con `reportsTo` (formato comprobado en el código de Paperclip 2026.1214.0; al importar, las revisiones periódicas quedan apagadas y el presupuesto en 0). Paquete `mda-ops-paquete-DEC30.zip` en `respaldos-locales/` (fuera de git). **Falta:** importarlo en el Paperclip local para verlo.

899. **Marco cotiza con factor 28** (2026-12-30), orden de Don Marc (ítem 897) con el sí de la usuaria. `💰 API Cotizador` de WhatsApp (`zAhV8gEsXD8dCrXq`) y Telegram (`HaSG63Q9C2tGOLH3`) manda `factor_precio: 28`; producción sigue con 23 por defecto y la app web no cambia. Probado con el nodo real en un flujo temporal (borrado): 2 cajones 152×45×52 = $714 c/u ($586,50 con 23). Respaldos: `respaldos-locales/*-antes-factor28-2026-12-30.json`. **Falta:** Mónica (app del ingeniero) sigue con el factor del panel; sacar el 28 fijo cuando Don Marc entregue su lógica de precios.

900. **Marco avisa a Don Marc en el momento del estimado** (2026-12-30), su pedido del ítem 897 con el sí de la usuaria. Antes, el aviso salía recién cuando el cliente aceptaba (si no aceptaba, nunca). Ahora: correo «🧾 Estimado enviado al cliente» apenas Marco da el precio (una vez por cotización), y el caso completo sale después, como siempre, si acepta. Ese primer aviso no cierra el aviso único ni consume las preguntas. El estimado al cliente ahora dice que el precio final se confirma con una cotización formal de CE. WhatsApp, Telegram y el subflujo `zqzY6UDzgefWGkhv`; 4 casos simulados bien. **Error en la prueba:** el correo de prueba (datos del 306) se fue a cratingexpress01 sin «[PRUEBA]» (filtro mal hecho; memoria `prueba-correo-forzar-destinatario`). Respaldos `*-antes-aviso-estimado-2026-12-30.json`. **Falta:** verlo con un cliente real; `aviso.estimado_avisado` no se reinicia si el mismo cliente pide otra cotización más adelante (igual que el aviso único).

901. **Aviso al vendedor con resumen y no con la conversación entera; prueba nueva solo a risosadmi** (2026-12-30), pedido de la usuaria («se ve demasiado desordenado»). El subflujo `zqzY6UDzgefWGkhv` manda las últimas 80 líneas a Groq (`gpt-oss-120b`) y el correo lleva 3 a 5 viñetas; si Groq falla, van los últimos 6 mensajes. **Regla de la usuaria: ninguna prueba a cratingexpress01 ni a correos reales salvo que ella lo diga** (memoria `prueba-correo-forzar-destinatario`; el script de prueba afirma el destinatario antes de correr). Prueba enviada a risosadmi con los datos del 306: 2 cajones 96×58×45 = $1.092 con factor 28 ($546 c/u; con 23 eran $897), el texto que vería el cliente y el aviso. Respaldo `zqzY6UDzgefWGkhv-antes-resumen-2026-12-30.json`. **Falta:** que la usuaria revise el correo.

902. **Factores del cotizador explorados para Don Marc** (2026-12-30), pedido de la usuaria. La API usa 23 si no se envía factor (predeterminado del panel; respaldo en código 28); el panel trae 23, 28, 30, 34 y 40. El factor = precio de hoja de plywood ×3; no toca pallets ($60/hoja) ni las cajas chicas (mínimo $142). **La tabla de Don Marc del 306 ($586,50 c/u, total $1.713) sale con 23, no con 28**: con 28 Marco da $714 c/u ($1.968). Documento: https://claude.ai/artifact/F6XVFYMa2Bf6azKdoyhAbd. **Falta:** que Don Marc decida entre volver Marco a 23 o marcar 28 en el panel.

903. **Corte de día 31-dic — diagnóstico limpio; Don Marc sin comentarios nuevos** (2026-12-31): 45 flujos (41 activos), 0 errores desde el 30-dic 20:00 UTC; solo disparadores (Marco, Sales AI, vigía y guardián). Cola de posts vacía (empresas 1 y 6); panel, docs y firma de Meta sin cambios. Notion: la entrada del 30-dic no tiene negritas y las propiedades siguen del 28-dic. En su entrada, la usuaria anota que armará todos los ejemplos con los factores para que Don Marc confirme si la API cotiza bien (ítem 902). Ítems 893 a 895 archivados.

904. **MDA-Ops importado en el Paperclip local y DGO-01 reescrito como agente** (2026-12-31), pedido de la usuaria. Paquete importado como compañía nueva «MDA-Ops DEC31» (24 agentes, todos en pausa, sin revisión periódica; la «MDA-Ops» vieja del 22-dic sigue intacta). Especificación v0.2 (`mda-activos/docs/especificacion-dgo-01-v0.2-agentes.md`): agente «Registro de Activos (DGO-01)» bajo DAGO, que toma tickets «Alta de activo» y llama a `dgo01.py` (Python, con las reglas R1 a R8), que guarda en MySQL; sin pantallas ni Laravel. **Ojo:** `company import --collision skip` sobre una compañía existente duplicó 18 nodos (solo reconoció 6 por su slug); se borró y se reimportó limpia. Para sumar nodos, reimportar como compañía nueva. Paquete `mda-ops-paquete-DEC31.zip`. **Falta:** construir `dgo01.py` y el esquema MySQL (paso 1 de la v0.2).

905. **DGO-01: estructura vacía armada, sin repo** (2026-12-31), pedido de la usuaria («no vamos a ocuparlo aún, solo crea todas las estructuras»). En `C:\SOLANGE RESPALDOS\mda-activos\`: `sql/` (esquema `mda_activos` con activos, bitácora, pendientes, proyectos, titulares y categorías; candados: AST que no se reutiliza, sin duplicado exacto, bitácora y activos que no se borran), `dgo01/` (CLI con registrar, resolver, importar e indicador, que responden «por construir»), `tests/` (P1 a P10 en espera), `plantillas/` y README. **Sin probar:** el SQL no se cargó (MySQL de Laragon apagado; pymysql y pytest sin instalar, a propósito).

906. **Aviso al vendedor: solo cuando el cliente acepta y sin descuento salvo que lo pida** (2026-12-31), corrección de la usuaria. Se quitó el aviso en el momento del estimado (ítem 900): WhatsApp, Telegram y el subflujo ya no lo mandan y, si llegara ese motivo, el subflujo no envía nada. El renglón del descuento (y «💲» en el asunto) solo aparece si el cliente pidió descuento en la conversación (frases en español e inglés, mirando solo sus mensajes, aunque ocupen varias líneas; probado con 6 casos). El estimado al cliente sigue diciendo que se confirma con una cotización formal. **Ojo:** Don Marc había pedido enterarse antes que el cliente (ítem 897); la usuaria decidió así. Prueba a risosadmi: el correo real (cliente acepta) con 5 fotos del 306, sin recuadro de prueba. **Falta:** que la usuaria confirme que llegaron las fotos. En el lead 306, «Nos conoció por» dice «y por unidad» (dato mal capturado). Respaldos `*-antes-solo-acepta-2026-12-31.json`. Después, a pedido de la usuaria, se quitó también el renglón «🔥 Aceptó el estimado… mándale el precio final» (el vendedor ya sabe para qué es); el recuadro solo aparece si hay algo más (descuento pedido, preguntas, pedido especial).

907. **Aviso al vendedor: citas textuales del cliente en vez de resumen** (2026-12-31), pedido de la usuaria («el resumen no dice nada nuevo»). El subflujo arma una lista numerada con los mensajes del cliente (WhatsApp y llamadas, sin descripciones de fotos ni repetidos) y Groq solo elige hasta 8 números de los que aportan algo que no está en los datos (dudas de precio, cambios, condiciones de envío, pedidos de un asesor). El texto va tal cual del chat, así que no se puede inventar. Si Groq falla, van los últimos 4 mensajes del cliente con más de 3 palabras. Probado con el chat del 306 (2 corridas parecidas: DSV, «no me dejan que embarque en consolidado», una sola caja, dudas de precio, pide asesor) y prueba con fotos a risosadmi. Respaldo `zqzY6UDzgefWGkhv-antes-citas-2026-12-31.json`.

908. **Marco: varias piezas no son varios cajones; pregunta antes de cotizar** (2026-12-31), pedido de la usuaria (trato 306: «una caja donde van 2 plataformas» se cotizó como 2 cajones). En el 03 Generador IA, «cantidad» cuenta cajones: «2 cajas» sí lo es; «dos plataformas», «3 máquinas» o «son 2» se guardan como piezas. Con todo listo para cotizar, Marco pregunta una vez «¿van juntas en un solo cajón o cada una en su propio cajón?»; si van juntas, «¿esa medida es del conjunto o de cada una?» y, si es de cada una, pide la del conjunto. Cada pregunta, máximo 2 veces; si no aclara, cotiza separadas con la nota de siempre. El orden del 01 no se tocó. La nota «lo calculé como N cajones separados» ya no sale si el cliente aclaró; el aviso muestra «1 cajón con las 2 plataformas juntas». Simulado con el parser real (9 conversaciones, español e inglés). «Cómo nos conociste» ya estaba corregido desde el 28-dic. **Falta:** verlo en una conversación real. Respaldos `*-antes-piezas-2026-12-31.json`.

909. **Mónica: letra blanca, Procesamiento de Órdenes para recurrentes y unidades dudosas** (2026-12-31), pedidos de Don Marc en reunión. (1) Letra blanca en «INCLUYE», «NO INCLUYE» y «Procesamiento de Órdenes». (2) Cliente recurrente (decidido por la usuaria: CE ya le escribió en otro hilo de Gmail en el último año, mismo correo o dominio) recibe la versión de 2 líneas; el nuevo, los 3 pasos con el pago. Ojo: el texto de Don Marc habla de «cliente con crédito»; un recurrente sin crédito también recibe la versión corta. (3) La conversión ya era exacta (25-nov); ahora, si la unidad no se puede convertir o no hay unidad y la caja sale enorme, pide los datos en pulgadas y libras en vez de cotizar como pulgadas; se suman las toneladas. 29 casos simulados bien. Subido a `DESARROLLO_SOL` (`8e47c51`). **Falta:** que el ingeniero reimporte `1_Procesador_v15.json` y verlo con un correo real.

910. **Firma HTML de cratingexpress01 puesta y G54 caído** (2026-12-31), pedido de la usuaria. Firma «FIRMA HTML ANCHA» (mismo diseño de `footer-ce-1200.png`, 760 px) creada como delegada y puesta como predeterminada; «FIRMA MARCO VERSION» queda guardada. Imágenes en la biblioteca del sitio de CE (ids 16912 a 16917, `documentos/firma-ce/para-gmail/urls-sitio-ce.json`). Mónica: reconoce `terminos-y-condiciones` para no repetir «Attention Please» (`bd2b47f`, hasta reimportar el procesador sale repetido). **G54:** la API da 500 en todo desde entre las 17:00 y las 19:00 UTC; Marco responde, pero no guarda el lead ni el CRM y no puede leer las fotos. La simulación con fotos (número de prueba 15550142026) no llegó al panel por eso.

## Error conocido

`API Error: 400 messages: text content blocks must be non-empty` — ocurre en la interfaz web de Claude Code (no en n8n) cuando el historial de conversación tiene bloques de texto vacíos tras llamadas a herramientas. Es un bug de la plataforma. Si ocurre: iniciar nueva sesión; este archivo CLAUDE.md proporciona todo el contexto necesario automáticamente.

## Historial de cambios relevantes

Ítems 1 a 142 (hasta el 2026-07-16) y la sección vieja de Nomify (fuera de nuestro alcance) archivados en `PROYECTO-SOL/historial/changelog-2-items-1-142-y-323-440-hasta-2026-10-16.md` el 2026-10-23.

---

## Reportes Diarios

> Solo los últimos 3 reportes (regla cambiada el 2026-10-30, antes 7 días, para gastar menos uso: CLAUDE.md se carga entero en cada sesión). Al agregar uno, mover el más viejo a `PROYECTO-SOL/historial/reportes/AAAA-MM-DD.md`.

---

### 2026-12-31 (Jueves)

Arranqué con la rutina: cero errores en los agentes y, en la entrada del DEC30, Don Marc todavía no había comentado. Después seguí con MDA: importé la estructura en el Paperclip local como «MDA-Ops DEC31», con sus 24 nodos colgados de cada jefe, reescribí DGO-01 como agente y dejé armada toda la estructura vacía (base de datos, comandos y pruebas) para cuando la usemos; por ahora no se construye nada más. Con Marco corregí el aviso al vendedor: ahora sale solo cuando el cliente acepta el estimado, el descuento aparece solo si el cliente lo pidió y, en vez de un resumen, lleva citas textuales de lo que dijo el cliente. También le enseñé que varias piezas no son varios cajones: en el caso de PUBLIMAGIC la clienta hablaba de un solo cajón con dos plataformas y Marco cotizó dos, así que ahora pregunta si van juntas o separadas antes de cotizar. Además, volví a sacar las muestras de los factores de precio.

En la reunión con Don Marc salieron tres cambios para Mónica y ya quedaron hechos: letra blanca en los resaltados de INCLUYE y NO INCLUYE; «Procesamiento de Órdenes» corto, de dos líneas, para los clientes que ya compraron, y la versión completa para los nuevos; y, si un cliente manda medidas en centímetros o kilos, la conversión exacta a pulgadas y libras, o pedirle los datos si la unidad no es clara. Se lo paso yo al ingeniero para que reimporte el procesador. Después cambié la firma de la casilla de Crating Express: mantuve el mismo diseño de la imagen, pero en HTML y más ancha, para que se lean mejor los datos. La puse como delegados en cratingexpress01, con las imágenes subidas al sitio, y la anterior quedó guardada por si hay que volver.

Al final simulé una conversación de Marco con fotos para ver cómo se ven en el panel. La primera vez la API de G54 estaba caída (error 500 desde la tarde) y no se guardó nada; cuando volvió la repetí y esta vez Marco leyó las fotos y el trato quedó en el CRM. Lo que se ve en el panel, por ahora, es la descripción de la foto y no la imagen, porque a G54 no le llega ningún enlace; eso sigue en los pedidos al ingeniero. Me quedo esperando que Don Marc decida si el factor queda en 23 o en 28. Todo quedó subido.

---

### 2026-12-30 (Miércoles)

Arranqué con la rutina: cero errores en los agentes y, en la entrada del DEC29, Don Marc todavía no había comentado. Después seguí con MDA: aclaré que no es una aplicación sino un sistema completo de agentes (Paperclip, Hermes, Python), releí toda la documentación de Notion y armé la estructura entera: MDA como cerebro, con WaltD, ISX, RISOS y MIA debajo. Decidí que DAGO va dentro de WaltD (se puede mover después), que el inventario va en Laravel con MySQL, que los agentes van en Python y sin G54, y quedó claro que la dirección de RISOS es mía. Con eso dejé la estructura hueca lista en un paquete de Paperclip, con 23 nodos y cada uno colgado de su jefe; falta importarla y empezar a llenar DAGO con DGO-01.

A media mañana llegó la nota urgente de Don Marc sobre el caso de PUBLIMAGIC. La revisé contra lo de ayer y apliqué lo que pidió: Marco cotiza con factor 28 y le avisa a él apenas manda el estimado, sin esperar a que el cliente acepte; el estimado ahora dice que el precio final se confirma con una cotización formal. En la prueba se me fue un correo a cratingexpress01 por error, así que dejé como regla que ninguna prueba sale a correos reales si yo no lo digo. También cambié el aviso para que traiga un resumen de la conversación y no el chat entero, y la prueba nueva me llegó solo a mí. Como el precio salió más caro, revisé todos los factores de la API y encontré que la tabla de Don Marc sale con factor 23, no con 28; lo confirmé a mano en el cotizador en línea con el nombre PRUEBA (mismos números, sin enviar ningún correo) y le armé un documento con el ejemplo de los cinco factores.

Al final revisé la suma de una columna en córdobas: lo visible da C$35.938,04 y el total dice C$36.255,04, así que sobran C$317 que vienen de una fila fuera de la captura o de una fila oculta. Me quedo esperando que Don Marc decida si Marco vuelve a 23 o si el 28 pasa a ser el predeterminado del panel. Todo quedó subido.

---

### 2026-12-29 (Martes)

Arranqué con la rutina: cero errores en los agentes y, en los comentarios del DEC28, Don Marc vio lo positivo del primer cliente real de Marco, pidió que mientras probamos al cliente le llegue un estimado y no una cotización, y quiso ver el Motor de Ventas de G54. Con eso ajusté a Marco: si el cliente cambia el tipo de cajón después del estimado, vuelve a calcular (en el caso de PUBLIMAGIC, solo la base daba $270 y no $897); el aviso al vendedor ahora lleva el logo y el nombre de Crating Express, dice «estimado por confirmar» y ya no habla de cotización ni de G54, y el descuento solo se menciona si el cliente pregunta. También le enseñé qué hacer cuando piden un tipo de cajón que no estimamos: le da las opciones, pide detalle y fotos y lo pasa al vendedor como pedido especial; probé el correo con fotos reales y llegaron las tres adjuntas.

Con el Motor de Ventas hubo una confusión: armé una página sobre el agente de chat, pero lo que Don Marc quiere ver es el CRM del panel de G54, así que eso se lo muestro yo directamente; su pregunta de por qué «G54 cotiza» también ya la respondí. Después entré a la automatización de MDA con lo que bajé de Notion: los seis procesos elegidos, sus fichas y el catálogo de WaltD. Decidí empezar por DGO-01, el registro de activos, porque es la base que usan los demás, incluido DGO-13 de Google Business Profile, que Don Marc anotó para empezar; además, DGO-11 ya está casi hecho con la skill de activos. Me queda definir dónde vive el inventario (una hoja de Google o una base de datos) y qué es exactamente AGS, que el catálogo nombra como lo que supervisa todo.

Entre lo demás, ordené la lista de reservas de Expedia del 16 al 30 de diciembre para el counter. Mañana sigo con la especificación de DGO-01, con Crating Express como primer caso. Todo quedó subido.
