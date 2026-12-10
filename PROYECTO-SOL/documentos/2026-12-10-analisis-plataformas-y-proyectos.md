# Análisis de plataformas y proyectos — DEC-10-2026

Versión final con las modificaciones de la usuaria (respuesta a Don Marc, comentario «¿dónde puedo verlo?» de la entrada del DEC-09).
Documento vivo: https://claude.ai/artifact/Jy45U7RvDU3GwQREqjq6Tm

## Resumen

Todo lo que nos toca ya está construido y funcionando; lo que falta es que pase a producción y que se pruebe con clientes reales. De 9 frentes, 6 están listos de nuestro lado y 3 esperan al ingeniero o indicaciones. Hoy se terminaron los arreglos de Bubble 54, el inglés visible del sitio de Crating Express y la parte nuestra de TikTok en G54.

El cuello de botella no es construir: es llevar a producción lo ya hecho (21 pedidos en el Éxodo, el arreglo del cotizador y Mónica v15) y medir resultados reales de Crating Express. Este análisis reemplaza al del DEC-09, que no quedó publicado.

## Estado de cada proyecto

| Proyecto | De nuestro lado | Qué falta | Quién |
|---|---|---|---|
| Bubble 54 (agente de voz para negocios) | Listo (revisión del NOV-28 completa) | Los 27 arreglos de la revisión quedaron hechos (DEC-09 y DEC-10). Cuando se suba la versión, correr 3 migraciones en el servidor. Falta método de facturación (será el mismo que el de g54 por lo que solo se aguarda), todo funcionando con pruebas en el servidor montado | |
| Marco (WhatsApp, Telegram y llamadas de CE) | Listo | Confirmar con clientes reales | Clientes reales |
| Sitio web de Crating Express | Listo (16 tandas, DEC-07 a DEC-10) | completado | |
| Cotizador de CE (versión S) | Listo, en producción | El arreglo de 24×24×24 (5 cajas siguen saliendo en $142) y otros 9 cambios esperan en `DESARROLLO_SOL`; falta subir el logo. | Ingeniero |
| Mónica v15 (correos de CE con el tono de Lea) | Listo | Sus 7 cambios no están en la rama de producción: ya se reportó, en orden | Ingeniero |
| G54 · Redes sociales (módulo 1) | Listo: 26 agentes activos, 0 errores; TikTok listo de nuestro lado (DEC-10) | todo probado a exepción de la preparación de tiktok que está en esper de permisos. | Sol |
| G54 · Panel y servidor | No nos toca | 21 pedidos en el Éxodo: 12 de correo, 7 del servidor y el CRM, 1 de métricas y 1 de seguridad. | Ingeniero |
| Hermes / Grillo (automatización MDA) | Prueba lista en esta PC, con 3 habilidades de MDA | Fue solo una prueba. El perfil completo se arma cuando se pida y autoricen los perfiles. | Don Marc |
| Personajes y avatares de G54 | Bocetos | En espera de indicaciones. | Don Marc y Sol |
