# Cambios a la base de preguntas de Marco (Airtable appUOYi54iBfaDcLn / tblcG3qysgGXizgqc), 7-dic-2026.
# Fuente de cada dato: Preguntas frecuentes, Contáctenos y Términos de cratingexpress.com (copia del 7-dic),
# perfil de CE en G54 (horario, dirección, cobertura) y las preguntas que CE cargó en G54 (WA_FAQs).
# Reglas: ningún precio (solo el cotizador), descuentos y costos de entrega los confirma un vendedor
# (traba de logística del 5-dic), nada que no esté publicado por CE.
# Las palabras clave van sin tildes y en minúscula: el nodo compara contra el mensaje sin tildes.
# Palabra con «_» = frase (mismo_dia busca «mismo dia»). Sin palabras comunes del pedido (cotización, medidas, correo, entrega):
# esas aparecen en casi toda conversación y meterían la respuesta equivocada.
# activo NO = no se usa (repetida o sin dato confirmado; queda para Don Marc).

CAMBIOS = {
    # ¿Pueden entregar el mismo día?
    'rec4xFmeyzGqmLArk': {
        'activo': 'SI',
        'respuesta_corta': 'Sí, se puede entregar el mismo día según el volumen y la hora en que se confirme la orden (por ejemplo, si se confirma antes de las 10 a. m.). La urgencia no tiene cargo extra.',
        'respuesta_larga': 'Aceptamos pedidos urgentes. Podemos entregar el mismo día dependiendo del volumen y de la hora en que se confirme la orden: por ejemplo, si confirmas antes de las 10 a. m., puede estar lista ese mismo día. No cobramos extra por la urgencia. Un vendedor te confirma si tu pedido puede salir hoy.',
        'keywords': 'mismo_dia same_day hoy urgente urgencia rapido rapida urgent today asap emergencia',
    },
    # ¿Hacen entregas el mismo día? (repetida de la anterior)
    'recqAn1TgWjrdflcZ': {'activo': 'NO'},
    # ¿Pueden venir a tomar las medidas a mi local?
    'rec6ue2exuEnBtWE4': {
        'activo': 'SI',
        'respuesta_corta': 'Sí: si estás dentro de la ciudad de Doral, vamos a tomar las medidas sin costo adicional. Fuera de Doral, un vendedor coordina la visita contigo.',
        'respuesta_larga': 'Si estás dentro de la ciudad de Doral, FL, podemos ir a tomar las medidas de tu producto sin costo adicional. Si estás fuera de Doral, un vendedor coordina la visita contigo. También puedes mandarnos las medidas en pulgadas (largo x ancho x alto) por aquí.',
        'keywords': 'tomar_medidas medir visita visiten vengan tecnico measure visit',
    },
    # ¿Dónde están ubicados y a dónde llegan?
    'rec6wcLJmj7aoCJcH': {
        'activo': 'SI',
        'respuesta_corta': 'Estamos en Doral, Miami (7764 NW 64 Street, Doral, FL 33166). También vamos a embalar a tu ubicación en Miami y el sur de Florida (servicio on-site).',
        'respuesta_larga': 'Nuestro taller está en 7764 NW 64 Street, Doral, FL 33166. Además del taller, ofrecemos embalaje en tu ubicación (on-site) en Miami y el sur de Florida: nuestro equipo va con los materiales y arma el embalaje ahí. El costo de ir a tu zona te lo confirma un vendedor.',
        'keywords': 'donde ubicados ubicacion direccion taller oficina cobertura on-site onsite where located address location',
    },
    # ¿Qué tipos de embalaje ofrecen?
    'rec6yCJ6vQHYccMVY': {
        'activo': 'SI',
        'keywords': 'tipos catalogo servicios ofrecen opciones catalog products services',
    },
    # ¿Pueden proporcionar muestras? — no está publicado por CE
    'recBs0iEVFw6CIYyT': {'activo': 'NO'},
    # ¿Qué información necesitan para darme una cotización? — pide peso, zip y foto, y Marco pide otros datos: no se usa
    'recDMFmt5si57eN1f': {'activo': 'NO', 'keywords': 'requisitos requirements'},
    # ¿Qué métodos de pago aceptan?
    'recI8hn35y46Ed6eu': {
        'activo': 'SI',
        'keywords': 'pago pagos pagar metodos tarjeta tarjetas zelle transferencia ach cheque cheques deposito payment pay card transfer',
    },
    # ¿Qué es la certificación ISPM-15 y por qué importa?
    'recIcg71niy4qpi3B': {
        'activo': 'SI',
        'respuesta_corta': 'Es la norma internacional que exige que la madera de los embalajes de exportación esté tratada con calor (HT). Todos nuestros embalajes la incluyen, con su sello, sin costo extra.',
        'respuesta_larga': 'ISPM-15 (o NIMF-15) es la norma fitosanitaria internacional que exige que la madera usada en embalajes de exportación esté tratada térmicamente (HT) para eliminar plagas. Sin ella, muchos países retienen o rechazan el envío en la aduana. En Crating Express todos los embalajes de madera llevan el sello ISPM-15 sin costo adicional.',
        'keywords': 'ispm ispm-15 ispm15 nimf nimf-15 certificacion certificado exportar exportacion aduana aduanas tratada tratamiento ht phytosanitary export',
    },
    # ¿Qué es ISPM-15 o NIMF-15? (repetida de la anterior)
    'recXq4Uugt3EhrRSm': {'activo': 'NO'},
    # ¿Qué pasa si las medidas que di estaban mal?
    'recJezqFD0FonM8ux': {
        'activo': 'SI',
        'respuesta_corta': 'Fabricamos con las medidas que nos das. Si hubo un error, a veces se puede adaptar el cajón con un cargo extra; si no, hay que hacerlo de nuevo, porque las ventas son finales. Un vendedor revisa tu caso.',
        'respuesta_larga': 'Fabricamos exactamente con las medidas que nos das. Si hubo un error, según cuánto sea y en cuántos lados, a veces se puede adaptar el cajón con un cargo extra; si no se puede, hay que hacerlo de nuevo, porque todas las ventas son finales. Un vendedor revisa tu caso. Por eso conviene medir dos veces (en pulgadas) antes de confirmar, o pedirnos que vayamos a medir si estás en Doral.',
        'keywords': 'medidas_mal error equivoque equivocadas equivocada incorrectas incorrecta wrong mistake',
    },
    # ¿Cobran por cotizar?
    'recNFvKD36hTx8nNk': {
        'activo': 'SI',
        'respuesta_larga': 'No. Las cotizaciones y estimados que pides por la web, por correo o por aquí son gratis y sin compromiso de compra. Si estás dentro de la ciudad de Doral, también podemos ir a tomar las medidas sin costo adicional.',
        'keywords': 'cobran cobra gratis gratuita gratuito free charge',
    },
    # ¿Qué son los cajones para ferias comerciales?
    'recOVOyhDoqD6dBqd': {
        'activo': 'SI',
        'keywords': 'feria ferias comercial exhibicion exhibiciones show evento eventos exposicion stand stands trade reutilizable reutilizables exhibition',
    },
    # ¿Cobran impuestos (sales tax)? — no está publicado por CE
    'recOeXQOALwAZs3YZ': {'activo': 'NO'},
    # ¿Cuánto cuesta en general un embalaje?
    'recOkFDVCpR48ElfN': {
        'activo': 'SI',
        'keywords': 'precio precios cuesta cuestan vale rango cost price how_much',
    },
    # ¿Las primeras compras deben pagarse por adelantado?
    'recRFkBfHjE8OZpWr': {
        'activo': 'SI',
        'respuesta_corta': 'Sí, los clientes nuevos pagan la primera compra por adelantado. Después de las primeras 2 o 3 órdenes se puede pagar contra entrega.',
        'respuesta_larga': 'Los clientes nuevos pagan su primera compra por adelantado. Después de completar las primeras 2 o 3 órdenes y tener una relación comercial, aceptamos pago contra entrega (efectivo o cheque). Para clientes habituales se pueden evaluar otras condiciones de pago.',
        'keywords': 'adelantado anticipado anticipo primera_compra contra_entrega cod advance upfront',
    },
    # ¿Cómo puedo abrir una cuenta corporativa?
    'recRxagAa3JjNVgXQ': {
        'activo': 'SI',
        'categoría': 'cuenta corporativa',
        'keywords': 'cuenta_corporativa corporativa corporativo credito contrato corporate account',
    },
    # ¿Aceptan devoluciones?
    'recUmkVlnjSSjDBVN': {
        'activo': 'SI',
        'keywords': 'devolucion devoluciones devolver reembolso return returns refund',
    },
    # ¿Los cajones incluyen cuños ISPM-15?
    'recUv7ldDFhD3L0oC': {
        'activo': 'SI',
        'keywords': 'cuno cunos sello sellos stamp stamped',
    },
    # ¿Hay cargo por entrega? — el sitio dice dos cosas distintas: un vendedor lo confirma
    'recXLGhvv3iXHCqAb': {
        'activo': 'SI',
        'respuesta_corta': 'El costo de entrega depende de tu zona y del pedido; un vendedor te lo confirma. Ayuda que nos des tu zip code.',
        'respuesta_larga': 'El costo de entrega depende de la zona y del pedido, y un vendedor te lo confirma junto con la cotización. Para eso ayuda que nos des el zip code de entrega. La urgencia (entrega el mismo día) no tiene cargo extra.',
        'keywords': 'cargo delivery domicilio flete transporte zip shipping costo_de_entrega cobran_la_entrega',
    },
    # ¿En qué zip codes entregan sin cargo? — el sitio dice dos cosas distintas: Don Marc
    'recreBe0Q87tnJjUM': {'activo': 'NO'},
    # ¿Qué pasa si hay un problema con mi pedido?
    'recXbwUbpmGcEz3Me': {
        'activo': 'SI',
        'keywords': 'problema problemas queja reclamo defecto issue complaint problem',
    },
    # ¿Atienden fuera de Miami?
    'recdA8448fOCBmGWS': {
        'activo': 'SI',
        'respuesta_corta': 'Sí: atendemos Miami y el sur de Florida, y el resto de EE. UU. continental bajo ciertas condiciones.',
        'respuesta_larga': 'Nuestra base está en Doral, Miami. Atendemos Miami y el sur de Florida, y también el resto de EE. UU. continental bajo condiciones de recurrencia o contrato. Un vendedor evalúa tu caso.',
        'keywords': 'broward palm_beach orlando tampa otros_estados nacional cobertura outside',
    },
    # ¿Ofrecen protección interior foam o burbuja?
    'rece1oGK6kup3qDkJ': {
        'activo': 'SI',
        'respuesta_corta': 'Sí: foam, plástico de burbujas y esquineras. Es un servicio adicional que se suma a la cotización.',
        'keywords': 'proteccion foam espuma burbuja burbujas esquineras interior fragil delicado padding fragile protection',
    },
    # ¿Tienen garantía si el cajón llega dañado...?
    'recgWjsDWBGxC4U3y': {
        'activo': 'SI',
        'keywords': 'garantia dano danado danada rompio quebro roto reclamo reclamacion afectada damage damaged broken guarantee warranty',
    },
    # ¿Hay descuentos por volumen?
    'reckI51f6xwEs91zp': {
        'activo': 'SI',
        'respuesta_corta': 'Sí: desde 2 unidades en un mismo pedido aplica descuento, y mejora con más cantidad o pedidos recurrentes. El precio final con descuento te lo confirma un vendedor.',
        'respuesta_larga': 'Sí. Si pides 2 o más unidades para entregar en un solo envío, aplica descuento, y el precio mejora con cantidades grandes o pedidos recurrentes. El precio final con el descuento te lo confirma un vendedor.',
        'keywords': 'descuento descuentos volumen cantidad cantidades mayoreo rebaja oferta promocion discount bulk',
    },
    # ¿Hacen descuentos por volumen? (repetida de la anterior)
    'recuum060vgD1d49d': {'activo': 'NO'},
    # ¿Tienen un mínimo de pedido?
    'reckhpns3oAG5BZem': {
        'activo': 'SI',
        'respuesta_larga': 'No hay pedido mínimo: puedes pedir desde un solo cajón o palet hasta pedidos grandes. Desde 2 unidades en un mismo pedido aplica descuento; el precio final te lo confirma un vendedor.',
        'keywords': 'minimo minima minimum',
    },
    # ¿Cuándo recibo la confirmación de mi orden?
    'recmOVfL0oelGxixp': {
        'activo': 'SI',
        'keywords': 'confirmacion confirman factura facturas invoice confirmation',
    },
    # ¿Cuál es el correo y teléfono de contacto?
    'recoAhSjAGhqjnvXk': {
        'activo': 'SI',
        'respuesta_corta': 'Correo: cratingexpress01@gmail.com | WhatsApp: +1 786-788-0417 | Oficina: +1 (786) 558-6007',
        'respuesta_larga': 'Puedes escribirnos a cratingexpress01@gmail.com o por WhatsApp al +1 786-788-0417, o llamar a la oficina al +1 (786) 558-6007. Estamos en 7764 NW 64 Street, Doral, FL 33166.',
        'keywords': 'contacto telefono llamar whatsapp comunicar oficina contact phone call reach',
    },
    # ¿Cuánto tiempo tardan en enviar la cotización? (horario corregido: 8 a 4)
    'recqOT6l3k6yL1pNa': {
        'activo': 'SI',
        'respuesta_corta': 'Normalmente el mismo día, si llega en horario de oficina (lunes a viernes, 8:00 a. m. a 4:00 p. m.).',
        'respuesta_larga': 'Si nos mandas los datos en horario de oficina (lunes a viernes, 8:00 a. m. a 4:00 p. m.), hacemos lo posible por responder el mismo día. Lo que llega fuera de ese horario se responde el siguiente día hábil. Atendemos emergencias fuera de horario, también sábados, domingos y feriados.',
        'keywords': 'tardan demora responden horario abren sabado domingo hours open',
    },
}
