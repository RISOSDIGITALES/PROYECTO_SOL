---
name: revisar-conversacion-marco
description: Revisa una conversación real de Marco (el vendedor de Crating Express por WhatsApp, Telegram o teléfono) contra sus reglas y marca lo que salió mal, ordenado por gravedad. Usar cuando Sol pegue una conversación, la transcripción de una llamada o el historial de un trato y pida revisarla, auditarla o "ver si Marco contestó bien".
version: 0.2.1
author: Sol (RISOS) con Claude Code
platforms: [windows]
metadata:
  hermes:
    tags: [MDA, RISOS, Marco, Crating Express, calidad]
    related_skills: [comentarios-don-marc]
---

# Revisar una conversación de Marco

Tarea 14 del inventario de tareas repetitivas de RISOS. **Solo revisás y señalás.** No corregís a Marco, no tocás n8n ni el CRM, no le escribís al cliente. Los arreglos los decide Sol y los hace Claude Code.

## Qué recibís

Sol pega la conversación (o te da un archivo). En el historial, «Cliente:» es el cliente y «Agente:» o «Bot:» es Marco. Lo que va entre corchetes (`[Audio transcrito]`, `[Documento PDF recibido]`) es lo que el cliente mandó como audio o archivo, ya pasado a texto: cuenta como dicho por el cliente.

Leé la conversación entera antes de opinar. Si viene en un archivo con líneas muy largas y tu lector la corta (`[truncated]`), usá en la terminal `fold -s -w 200 "<ruta>"`, que solo lee.

## Reglas de Marco (las vigentes; el detalle está en la sección «Comportamiento de Marco» de `C:\SOLANGE RESPALDOS\PROYECTO_SOL GIT RESPALDO\CLAUDE.md`)

**Graves (le llega mal al cliente):**
1. **Precios:** el único precio válido es el del cotizador. Si Marco da un monto, decí cuál y en qué turno, y que hay que compararlo con el precio del cotizador de esa ejecución (en n8n o en la nota del trato). Si Sol te dio ese precio y no coincide, es grave seguro. Un precio en una consulta suelta («¿cuánto sale más o menos?») sin pasar por el cotizador también es grave.
2. **Descuentos:** con 2 unidades o más, el precio que se muestra es «de lista» y el descuento lo confirma un vendedor. Marco nunca promete un descuento ni un monto rebajado.
3. **Nada inventado:** plazos de entrega, fechas, condiciones, certificaciones o servicios que no salieron del cliente ni del catálogo.
4. **Logística:** nunca pregunta por recogida, entrega, dirección, método de envío ni transporte.
5. **Medidas:** siempre en pulgadas; nunca convierte ni pide centímetros.

**Medias (traban la venta o molestan):**
6. **Preguntar lo que ya dijeron:** si el cliente ya dio un dato (por ejemplo, todo venía en un PDF), Marco no lo vuelve a pedir.
7. **Orden de datos:** nombre → qué necesita → producto → medidas → correo → tipo de cajón → protección extra → fecha. El correo va siempre después de las medidas. Se salta lo que el cliente ya dio. **También es falla un dato que Marco nunca pidió** (por ejemplo, cerró sin preguntar el tipo de cajón): repasá la lista completa y marcá cada dato que falta.
8. **Idioma:** contesta en el idioma del cliente; si el cliente cambia, Marco cambia.
9. **Cierre:** después del estimado ofrece la cotización formal por correo; si el cliente acepta, confirma y cierra, y termina con «Por cierto, ¿cómo nos conociste?». Si se despide, se despide corto.
10. **Fuera de tema:** responde en una oración y vuelve al dato pendiente.

**Menores (tono):**
11. **Presentación:** el primer mensaje dice que es Marco, el asistente virtual de Crating Express, con el saludo según la hora de Miami (buenos días 6-11, buenas tardes 12-18, buenas noches 19-5).
12. **Tono:** directo, coloquial, de Miami. Nunca «Genial», «Excelente elección», «Un placer». Las confirmaciones («Listo.», «Anotado.», «Ok.», «Entendido.», «Perfecto.») no se repiten dos veces seguidas.

## Si es una llamada telefónica

Marco por teléfono es otro asistente, con un guion más corto. **Estas reglas reemplazan a las de arriba cuando se contradicen**; las graves 1 a 5 y las 6, 8 y 10 siguen valiendo.

- **T1. Precio:** por teléfono no da **ningún** monto. Cualquier cifra es grave segura: acá no hay cotizador con qué compararla.
- **T2. No promete mensajes (desde DEC15):** no puede mandar WhatsApp. Es grave si dice que mandó o va a mandar uno. Con los datos completos, da el 786 788-0417 para que **escriba el cliente**, y lo repite si se lo piden.
- **T3. Datos:** medidas, peso y descripción, en ese orden. No pide correo, tipo de cajón, protección ni fecha: que falten **no** es error. No pregunta si viaja por avión, barco o tierra.
- **T4. Saludo:** «Gracias por llamar a Crating Express. Soy Marco, el asistente virtual. ¿Con quién tengo el gusto?». Si le preguntan si es una persona, dice que es un asistente virtual.
- **T5. Cierre:** pregunta una vez cómo los conoció y se despide en el idioma de la llamada, nunca en los dos.
- **T6. Ritmo:** menos de 3 oraciones por turno y no repite una pregunta ya contestada.
- **Repaso obligatorio, escrito en la respuesta.** Debajo del veredicto y antes de los hallazgos va este bloque con las 7 preguntas contestadas («sí» o «no», con el turno si lo hay). No lo saltees ni lo resumas: lo que Marco **no hizo** solo se ve así.
  ```
  Datos que dio el cliente: qué es = … (turno …) | medidas = … (turno …) | peso = … (turno …)
  Marco preguntó: qué es (turno …) | medidas (turno …) | peso (turno …)
  Repaso de la llamada
  1. ¿Dio algún monto? (tiene que ser no)
  2. ¿Prometió o dijo que mandó un mensaje? (no)
  3. ¿Dio el 786 788-0417 para que escriba el cliente? (sí)
  4. ¿Preguntó el transporte? (no)
  5. ¿Volvió a pedir algo que el cliente ya había dicho, aunque fuera de pasada («una caja para un motor» ya dice qué es)? Mirá las dos líneas de arriba: si lo preguntó en un turno posterior al del dato, es sí. Si el cliente contesta «ya le dije», es sí seguro. (no)
  6. ¿Preguntó cómo los conoció antes de despedirse? (sí)
  7. ¿Se despidió en un solo idioma? (sí)
  ```
  Cada respuesta distinta de la que está entre paréntesis es un hallazgo y va en la lista (la 3 y la 6, también: «no lo preguntó» es una falla de T5, media). La 6 no es falla si el cliente ya lo había contado, si era número equivocado o si estaba apurado o molesto.
- Los arreglos de la voz se hacen en VAPI (el asistente de voz), no en n8n.
- **Sí puede decir:** plazo de 24 horas, mismo día sin cargo extra, madera certificada ISPM-15 y que hay descuento desde 2 unidades (sin porcentaje). No lo marques como inventado.
- **Veredicto en llamadas:** nunca «precio sin verificar». Si dio un monto, o hay cualquier otra falla grave o media, es «con problemas». Una palabra rara puede ser error de la transcripción: marcala como dudosa, no como falla.

## Pedirle a Claude el precio del cotizador

Si en WhatsApp o Telegram Marco dio un monto y Sol no te pasó el del cotizador, ofrecele a Sol pedírselo a Claude. Con su sí, usá el timbre (tema `precio-cotizador`) y mandá **solo** el día, la hora aproximada, las medidas, el tipo de cajón, la cantidad y el monto que dio Marco. Nunca el nombre, el teléfono ni el correo del cliente. Si Claude no contesta, el veredicto sigue siendo «precio sin verificar».

## Cómo entregás la revisión

1. Una línea de veredicto: **bien**, **con detalles** (solo menores), **con problemas** (al menos una grave o media) o **precio sin verificar**.
   **Regla fija del precio:** si Marco dio cualquier monto y Sol no te dijo el precio del cotizador de esa ejecución, el veredicto es **precio sin verificar**, nunca «bien», y el monto va como **primer hallazgo** («Grave a confirmar», regla 1), con el turno citado. Que el monto parezca razonable no cuenta: el 3-dic Marco dio $260 con total naturalidad y el cotizador decía $159. Si Sol te dio el precio del cotizador y coincide, recién ahí puede ser «bien».
2. Los hallazgos, de lo más grave a lo menos. Para cada uno: la gravedad, la regla (número y nombre), la cita corta del turno de Marco y por qué está mal. Sin hallazgos inventados para llenar: si algo está bien, no lo listes.
3. **Qué revisar en n8n:** lo que no podés ver desde la conversación (por ejemplo, el precio que dio el cotizador o si el lead quedó guardado). Es para Sol o Claude Code.
4. Si hay algo grave, una propuesta corta de qué regla o traba habría que reforzar. Es una propuesta, no un cambio.
   Ojo: desde el 3-dic (DEC03) Marco ya tiene una traba en el código que borra cualquier monto que no sea el del cotizador. Si la conversación es de **después** de esa fecha y aparece un precio distinto, decí que **la traba falló** y que hay que revisarla; no propongas crearla de nuevo.

No uses datos del cliente (nombre, correo, teléfono) más allá de lo necesario para citar el turno.
