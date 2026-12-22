---
name: dam-checklist
description: Checklist de Digital Asset Management (activos digitales) por proyecto. Usar cuando pidan "revisá los activos de <proyecto>", "checklist de assets", "auditoría DAM", o antes de usar/publicar un logo, imagen, video, voz, música, personaje o prompt de un negocio (Crating Express, Orison, G54, un cliente). Revisa la base de Notion «Assets/Activos Digitales» punto por punto y entrega un semáforo con lo que falta. Solo lee: no cambia nada en Notion sin el sí de la persona.
---

# Checklist DAM (activos digitales)

Pedido de Don Marc (Notion, DEC21): «Crea una Skill (Claude) que funcione como un check list para Digital Asset Management». Borrador 0.1.0 (DEC22).

## Fuente de datos

Base de Notion **«Assets/Activos Digitales»** — data source `collection://31cf43e6-295a-8030-b319-000ba356ce11`
(página `31cf43e6-295a-8088-ab26-cdc5eeec1b52`, dentro de Backup & Seguridad).

Campos: `Nombre`, `PROYECTO` (CRATING EXPRESS, ORISON, CLIENTE, PERSONAL, OTRO), `TIPO DE ASSENT` (IMAGEN, VIDEO, VOZ, Musica de Fondo, PERSONAJE, MODELO/LoRA, TEXTO/PROMPT, Sinificados), `USO PRINCIPAL` (BRANDING, MARKETING, CONTENIDO REDES, WEB/SEO, EXPERIMENTAL), `Estado` (ACTIVO, EN PRUEBA, ARCHIVADO), `SENSIBILIDAD` (CONFIDENCIAL, Discrecion Solo Invitados), `MODELO IA`, `SEED/ID`, `Archivos y multimedia`, `CREACIÓN`, `Actualización`, `Notas`.

Si no hay acceso a Notion, pedir que peguen la lista de activos (o una exportación) y seguir igual.

## Pasos

1. **Alcance.** Qué proyecto (o todos). Si no lo dicen, preguntar una sola vez.
2. **Leer la base** filtrando por `PROYECTO`. Contar filas por tipo y estado.
3. **Checklist por activo** (cada punto: ✅ cumple · ⚠️ incompleto · ❌ falta):
   1. **Identificado:** nombre claro y único (sin «final2», «nuevo», «copia»).
   2. **Clasificado y coherente:** tiene `PROYECTO`, `TIPO DE ASSENT` y `USO PRINCIPAL`, y el tipo cuadra con el `MODELO IA` (un generador de video o avatar no produce «Musica de Fondo»; si no cuadra, ⚠️ «revisar tipo o modelo»).
   3. **Archivo presente:** `Archivos y multimedia` tiene el archivo o un enlace que abre (Drive, Notion). Sin archivo, el registro no sirve.
   4. **Versión vigente:** `Estado` puesto. Si hay dos ACTIVO del mismo tipo y uso (dos logos activos), marcar posible duplicado.
   5. **Fechas:** `CREACIÓN` puesta; `Actualización` en los últimos 12 meses para lo ACTIVO de BRANDING/MARKETING (si no, ⚠️ «revisar si sigue vigente»).
   6. **Origen y derechos:** en `Notas`, de dónde salió y si se puede usar comercialmente (propio, generado con IA, comprado con licencia, banco de imágenes). Imagen de banco o música sin licencia anotada = ❌. Nada de imitar marcas ni personajes ajenos.
   7. **Trazabilidad IA** (solo IMAGEN, VIDEO, VOZ, PERSONAJE, MODELO/LoRA generados con IA): `MODELO IA` y `SEED/ID` (o el prompt en `Notas`) para poder regenerarlo igual.
   8. **Sensibilidad:** si el activo es interno, borrador o tiene datos de clientes, `SENSIBILIDAD` puesta. Nunca claves ni tokens en la base: si aparecen, ❌ grave y avisar de inmediato (sin copiarlos en la respuesta).
   9. **Respaldo:** en `Notas` o en el enlace, al menos una segunda copia (Drive + repo, o Drive + disco). Una sola copia = ⚠️.
4. **Huecos del proyecto** (lo que *no* está en la base y debería): logo principal y variantes, paleta y tipografías, fotos reales de producto/taller, voz o personaje del agente (si tiene), música de fondo con licencia, plantillas de posts, textos base (descripción, propuesta de valor). Listar solo lo que falta, sin inventar que existe.

## Entrega

- Una tabla corta por proyecto: activo · tipo · semáforo · qué falta (una línea).
- Arriba, el total: «N activos · X ✅ · Y ⚠️ · Z ❌», y los ❌ graves primero (derechos, claves, sin archivo).
- Al final, máximo 5 acciones concretas en orden («subir el logo vectorial de CE a la fila X», «anotar la licencia de MARC THE PACKER»).
- Si la base tiene pocas filas, decirlo claro: el resultado vale tanto como lo cargado.

## Reglas

- Solo lectura. Proponer los cambios en Notion y hacerlos únicamente con el sí de la persona.
- No abrir ni copiar archivos marcados CONFIDENCIAL fuera de Notion.
- En español, fechas en formato EE. UU. (DEC22).
