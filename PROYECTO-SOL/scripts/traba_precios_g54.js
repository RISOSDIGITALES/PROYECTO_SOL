// 3-dic (ítem 751): traba de precios de la plataforma G54 (Community AI y Sales AI).
// La IA no puede escribir un monto que no esté en los datos de la empresa que recibió (perfil,
// catálogo, prompt del bot). Si escribe uno, se borra esa oración y se avisa que el precio lo
// confirma el equipo. Multiempresa: no hay ningún precio ni dato de un cliente acá.
function quitarPreciosNoAutorizados(msg, fuentes) {
  if (!msg) return { msg, cambiado: false, quitados: [] };
  const MONTO = /(?:US\s?)?\$\s?\d[\d.,]*(?:\s?(?:USD|usd|d[oó]lares|dollars))?|\b\d[\d.,]*\s?(?:USD|usd|d[oó]lares|dollars)\b/gi;
  const num = s => parseFloat(String(s).replace(/,/g, '').replace(/[^\d.]/g, ''));
  const permitidos = new Set(((String(fuentes || '')).match(MONTO) || []).map(num).filter(n => n > 0));
  const montos = msg.match(MONTO) || [];
  const malos = montos.filter(m => !permitidos.has(num(m)));
  if (!malos.length) return { msg, cambiado: false, quitados: [] };
  const ingles = /\b(the|you|your|we|our|price|quote|thanks|please|is|are|will)\b/i.test(msg)
    && !/\b(el|la|los|las|que|tu|te|nuestro|precio|gracias|es|son|para)\b/i.test(msg);
  const aviso = ingles
    ? 'Our team will confirm the exact price for your case.'
    : 'El precio exacto te lo confirma nuestro equipo según tu caso.';
  const partes = msg.split(/(?<=[.!?])\s+|\n+/);
  let puesto = false;
  const nuevo = partes.map(p => {
    if (!malos.some(m => p.includes(m))) return p;
    if (puesto) return '';
    puesto = true;
    return aviso;  // el aviso queda donde estaba la primera oración borrada
  }).filter(Boolean).join(' ').replace(/\s{2,}/g, ' ').trim();
  return { msg: nuevo, cambiado: true, quitados: malos };
}
