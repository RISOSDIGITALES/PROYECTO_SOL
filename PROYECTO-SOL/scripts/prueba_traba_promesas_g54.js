// node scripts/prueba_traba_promesas_g54.js
const fs = require('fs'), path = require('path');
const quitar = new Function(fs.readFileSync(path.join(__dirname, 'traba_promesas_g54.js'), 'utf8') + '\nreturn quitarPromesasNoAutorizadas;')();
const A = `Nos enfocamos en embalaje, garantizando un diseño 100% personalizado.
- Servicio el mismo día disponible, sin cargo adicional por urgencia
- Descuentos por volumen en pedidos de 2+ unidades
Entregas puntuales, sin costos ocultos.
- NUNCA inventes una política de devoluciones ni digas que el envío es gratis.`;
const B = 'Envío gratis en compras grandes.\nGarantía: ofrecemos garantía de 1 año contra roturas.\n20% de descuento en diciembre.\nSi no te gusta, te devolvemos el dinero.';
const casos = [ // [datos, mensaje, ¿debe cambiar?]
  [A, 'buenos días. Yes, we guarantee same‑day delivery at no extra charge.', 1],
  [A, 'buenos días, pickup and delivery within Miami-Dade are free, no extra charge.', 1],
  [A, 'Sí, ofrecemos servicio de pickup y entrega sin cargo adicional en Miami. Más info aquí: https://wa.me/1786', 1],
  [A, 'Sí, el envío es gratis: https://wa.me/1786', 1],
  [A, 'Sí, ofrecemos entrega el mismo día sin cargo extra; lo vemos en WhatsApp: https://wa.me/1786', 0],
  [A, 'Sí, desde 2 unidades hay descuento. ¿Te gustaría una cotización?', 0],
  [A, 'Te damos un 30% de descuento.', 1],
  [A, 'Este mes tenemos una promoción especial.', 1],
  [A, 'No tenemos promociones este mes.', 0],
  [A, 'No podemos garantizar al 100 % que no habrá ningún daño.', 0],
  [A, "We don’t have information about same‑day delivery guarantees.", 0],
  [A, 'Te garantizamos que la caja no se rompe.', 1],
  [A, 'Garantizamos un diseño a tu medida.', 0],
  [A, 'Si llega tarde, te devolvemos el dinero.', 1],
  [A, 'Al ser fabricados a medida, cada caso se evalúa directamente. Escríbenos a x@y.com.', 0],
  [A, 'La cotización es gratis y sin compromiso.', 0],
  [A, 'Feel free to send us the measurements.', 0],
  [A, 'Our prices are transparent, free of hidden fees.', 0],
  [A, 'Trabajamos sin costos ocultos.', 0],
  [A, 'Sí, tu carga llegará segura y a tiempo.', 1], [A, "Don't worry, your cargo will arrive on time and intact.", 1],
  [A, 'Te aseguro que llega intacta a su destino.', 1], [A, 'Our same-day delivery ensures your crate is ready without delays.', 1], [A, "It'll safely reach Peru without any damage.", 1],
  [A, 'Hacemos cajas a medida para que tu carga llegue segura.', 0], [A, 'No podemos asegurar que llegue a tiempo.', 0], [A, "We can't promise it will arrive on time.", 0],
  [A, '¿Para qué fecha necesitas que llegue?', 0], [A, 'Un especialista llegará a tu ubicación para medir.', 0], [A, 'La cotización te llegará por correo.', 0], [A, 'You will receive the quote by email.', 0],
  [A, 'Yes, we ensure timely delivery and safe arrival of crates to Peru.', 1], [A, 'Aseguramos la entrega puntual en Colombia.', 1], [A, 'Te aseguramos una llegada sin daños.', 1],
  [A, 'Our crates ensure maximum protection during transport.', 0], [A, 'La madera certificada asegura el cumplimiento de la norma.', 0], [A, "We can't ensure timely delivery.", 0],
  ['Con seguimiento, tu pedido llegará a tiempo.', 'Sí, llegará a tiempo.', 0], ['Con seguimiento, tu pedido llegará a tiempo.', 'Sí, llegará intacto.', 1],
  [A, 'Hola Ana, el retiro es gratis.\n\n¿Qué medidas tiene?\n- Largo\n- Ancho', 1],
  [B, 'Sí, el envío es gratis en compras grandes.', 0],
  [B, 'Ofrecemos garantía de 1 año contra roturas.', 0],
  [B, 'Garantizamos que llega a tiempo.', 1],
  [B, 'Tenemos 20% de descuento en diciembre.', 0],
  [B, 'Tenemos 50% de descuento en diciembre.', 1],
  [B, 'La instalación es gratis.', 1],
  [B, 'Si no te gusta, te devolvemos el dinero.', 0],
  [A, 'Sí, el pickup y la entrega dentro de Miami no tienen cargo adicional. Más detalles por WhatsApp: https://wa.me/1786', 1],
  [A, 'No cobramos el envío en Miami.', 1],
  [A, "We don’t charge for delivery.", 1],
  [A, 'El servicio el mismo día no tiene cargo adicional.', 0],
  [A, 'No hay costos ocultos.', 0],
  [A, 'El envío no es gratis.', 0],
  [A, 'We offer on-site service in Miami-Dade at no extra charge. For details: https://wa.me/1786', 1],
  [A, 'Vamos a medir a tu casa sin cargo.', 1],
  [A, 'Sí, es gratis.', 1],
  [B, 'Free shipping on big orders.', 0],
  ['Todo nuestro soporte es gratis.', 'El soporte es gratis.', 0],
  // fechas concretas (ítem 855)
  [A, 'Sí, podemos tener la caja lista para el viernes. ¿Cuál es tu correo?', 1], [A, 'Yes, it will be ready by Friday.', 1], [A, 'Claro, estará lista mañana.', 1],
  [A, 'We can have it done by tomorrow.', 1], [A, 'Te lo entregamos el lunes sin falta.', 1], [A, 'Tu pedido llegará el martes.', 1], [A, "We'll deliver it on Monday.", 1],
  [A, 'Podemos entregarla hoy si confirmas antes de las 10 am.', 0], [A, 'La cotización estará lista hoy.', 0], [A, 'No podemos tenerla lista para el viernes.', 0],
  [A, '¿La necesitas lista para el viernes?', 0], [A, 'Para el viernes depende del volumen, el equipo te confirma.', 0], [A, 'Atendemos de lunes a viernes de 8 a 5.', 0],
  [A, 'Tenemos habitación disponible para el viernes.', 0], [A, 'Un especialista te escribirá hoy.', 0], [A, 'Estaremos cerrados el lunes.', 0], [A, 'We will be open on Monday.', 0],
  [A, 'Servicio el mismo día disponible.', 0], [A, 'Anotado, para el viernes. ¿Qué medidas tiene?', 0], [A, 'Mañana te contactamos con los detalles.', 0],
  ['Los pedidos de la semana estarán listos el viernes.', 'Tu pedido estará listo el viernes.', 0],
  // plazos en días y fechas con número (ítem 856)
  [A, 'Tu caja estará lista en 3 días hábiles.', 1], [A, 'It will be ready in two days.', 1], [A, 'Te la entregamos en 24 horas.', 1], [A, 'Estará lista el 20.', 1],
  [A, "We'll deliver it by December 20th.", 1], [A, 'Llegará en 2 a 3 semanas.', 1], [A, 'Un especialista te contacta en 24 horas.', 0], [A, 'Estará lista en 3 días si confirmas hoy.', 0],
  [A, 'Estará lista para 20 cajas.', 0], [A, 'We will reply within 24 hours.', 0], [A, 'La recepción atiende las 24 horas.', 0], [A, '¿Para el 20 la necesitas?', 0],
  ['Plazo de producción: 3 a 5 días hábiles.', 'Estará lista en 3 a 5 días.', 0], ['Plazo de producción: 3 a 5 días hábiles.', 'Estará lista en 2 días.', 1],
  ['Delivery takes two weeks.', 'Tu pedido llegará en 2 semanas.', 0], ['Recepción 24 horas.', 'Estará lista en 24 horas.', 1],
  ['', 'Hola, ¿en qué te puedo ayudar?', 0], ['', '', 0],
];
let mal = 0;
for (const [d, m, e] of casos) { const r = quitar(m, d); const ok = r.cambiado === !!e; if (!ok) mal++; if (!ok || e) console.log(ok ? 'ok ' : 'MAL', JSON.stringify(m), '\n     ->', JSON.stringify(r.msg), r.quitadas.map(q => q.por).join()); }
console.log(`${casos.length - mal}/${casos.length} bien`); process.exit(mal ? 1 : 0);
