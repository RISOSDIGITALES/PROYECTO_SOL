// 3-dic (ítem 750): traba de precios para Marco.
// Ningún monto en dólares puede salir de la IA: el precio lo pone el cotizador (📝 Armar Mensaje Final).
// Solo se deja pasar el precio que ya se cotizó (datosRecolectados.precio_cotizado), para que en
// POST_COTIZACION la IA pueda repetirlo. Caso real: ejecución 82073, la IA dijo "$260 USD" y el cotizador $159.
function quitarPreciosInventados(msg, opts) {
  const { precioOk, isEN, faltaCorreo } = opts || {};
  if (!msg) return { msg, cambiado: false, quitados: [] };
  const MONTO = /(?:US\s?)?\$\s?\d[\d.,]*(?:\s?(?:USD|usd|d[oó]lares|dollars))?|\b\d[\d.,]*\s?(?:USD|usd|d[oó]lares|dollars)\b/gi;
  const montos = msg.match(MONTO) || [];
  const num = s => parseFloat(String(s).replace(/,/g, '').replace(/[^\d.]/g, ''));
  const ok = Number(precioOk);
  const malos = montos.filter(m => !(ok > 0 && Math.abs(num(m) - ok) < 0.01));
  if (!malos.length) return { msg, cambiado: false, quitados: [] };
  // Se borran las oraciones (o líneas) que traen un monto inventado.
  const partes = msg.split(/(?<=[.!?])\s+|\n+/);
  let nuevo = partes.filter(p => !malos.some(m => p.includes(m))).join(' ').replace(/\s{2,}/g, ' ').trim();
  const okTxt = ok > 0 ? ok.toLocaleString('en-US', { maximumFractionDigits: 2 }) : '';
  const aviso = ok > 0
    ? (isEN ? `Your estimate from our quote system is $${okTxt} USD; any extra will be confirmed by a specialist.`
            : `Tu estimado del cotizador es de $${okTxt} USD; cualquier extra te lo confirma un especialista.`)
    : (isEN ? "I'll give you the exact price from our quote system as soon as I have the details I need."
            : 'El precio exacto te lo doy con nuestro cotizador apenas tenga los datos que faltan.');
  if (!nuevo) {
    nuevo = aviso + (faltaCorreo ? (isEN ? " What's your email?" : ' ¿Cuál es tu correo?') : '');
  } else {
    nuevo = aviso + ' ' + nuevo;
  }
  return { msg: nuevo, cambiado: true, quitados: malos };
}
