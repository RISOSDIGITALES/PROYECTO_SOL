// 16-dic (ítem 836): tres respuestas que Marco daba mal. Solo se cambia el mensaje cuando pasa exactamente esto:
// 1) ofrece devolver dinero (la empresa no acepta devoluciones); 2) afirma algo sobre un seguro que no está en los datos;
// 3) a quien pregunta si se puede romper, y no tuvo ningún daño, le contesta como si ya se hubiera roto o le garantiza que no.
function trabaCompromisos(msg, o) {
  const plano = s => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[‘’]/g, "'").toLowerCase();
  const m = plano(msg), t = plano(o.texto), EN = o.isEN;
  const oraciones = m.split(/(?<=[.!?;])\s+|\n+/);
  const NO = /\b(no|nunca|not|never|cannot|sin)\b|n't\b/;
  const igual = { msg, motivo: null, escalar: false };

  const DEV = /\bdevoluci|\bdevolv|\bdevuelv|\breembols|\brefund|\bmoney[- ]back\b/;
  if (oraciones.some(f => DEV.test(f) && !NO.test(f) && !/llamada|mensaje|call|message/.test(f))) {
    return { ...igual, motivo: 'devolución', msg: EN
      ? "Since everything is custom-made, we don't accept returns and all sales are final. If there's a problem with your order, the team reviews your case: write to cratingexpress01@gmail.com or +1 786-788-0417."
      : 'Como todo se fabrica a medida, no aceptamos devoluciones y todas las ventas son finales. Si hay un problema con tu pedido, el equipo evalúa tu caso: escríbenos a cratingexpress01@gmail.com o al +1 786-788-0417.' };
  }

  const SEG = /\bseguros? (?:de|del|para|contra|incluid|adicional|opcional|basico)\b|\b(?:el|un|algun|ningun|los|incluye|incluyen|tienen|tiene|lleva|llevan|trae|traen|contratar|comprar|pagar|hay|ofrecen|ofrecemos|con|sin|y) seguros?\b(?! (?:que|de que)\b)|\binsurance\b/;
  // «no estoy seguro», «es seguro», «llega seguro»: ahí «seguro» no es una póliza
  const sinAdjetivo = s => s.replace(/\b(?:estoy|estas|esta|estan|estamos|es|son|sea|ser|mas|muy|bien|tan|menos|llegue|llega|llegan|viaja|viaje|viajan|queda|quede|embalaje|empaque|transporte|envio|cajon|metodo|servicio|de|por) seguros?\b/g, ' ');
  const hablaDeSeguro = s => SEG.test(sinAdjetivo(s));
  if (hablaDeSeguro(t) && hablaDeSeguro(m) && !hablaDeSeguro(plano(o.datosEmpresa)) && !/especialista|specialist|vendedor/.test(m)) {
    return { msg: EN
      ? "I'd rather have a specialist confirm the insurance question so I don't give you wrong information." + (o.faltaCorreo ? ' What email can they reach you at?' : ' They will contact you shortly.')
      : 'Lo del seguro prefiero que te lo confirme un especialista, para no darte un dato incorrecto.' + (o.faltaCorreo ? ' ¿A qué correo te puede escribir?' : ' Te va a contactar en breve.'),
      motivo: 'seguro', escalar: !o.faltaCorreo };
  }

  const PREOCUPA = /\bromp|\brompa|\bquiebr|\bquebr|\bdan(?:ar|e|en|os?)\b|\bintact|\bgolpe|\bbreak|\bdamage/;
  const YA_PASO = /\bllego\b|\bllegaron\b|\brompio\b|\brompieron\b|\bdano (?:mi|el|la)\b|\brot[oa]s?\b|\bdanad[oa]s?\b|\brecibi\b|\bmi pedido\b|\breclam|\barrived\b|\bbroke\b|\bbroken\b|\bdamaged\b|\breceived\b|\bmy order\b|\bclaim\b/;
  const disculpa = /\b(?:lamentamos|lamento|sentimos|disculpa)\b|\bsorry\b|\bapologi/.test(m) || /\b(?:abrir|open) (?:un |a )?(?:reclam|claim)/.test(m);
  const garantiza = oraciones.some(f => /\bgarantiz|\bguarante|\baseguramos que\b/.test(f) && !NO.test(f.split(/\bgarantiz|\bguarante|\baseguramos que\b/)[0]));
  if (PREOCUPA.test(t) && !YA_PASO.test(t) && (disculpa || garantiza)) {
    const cierra = o.enCotizacion ? '' : (EN ? ' Would you like me to quote a crate for it?' : ' ¿Quieres que te cotice un cajón para tu pieza?');
    return { ...igual, motivo: 'daños', msg: (EN
      ? "We build each crate to fit your piece, and for delicate items we can add interior protection (foam, bubble wrap or corner guards) at an additional cost. We can't promise there will never be any damage in transit, but if something happens the team reviews your case."
      : 'Hacemos cada cajón a la medida de tu pieza, y para algo delicado podemos sumar protección interior (foam, burbuja o esquineras), con costo adicional. No podemos prometer que nunca habrá un daño en el viaje, pero si algo pasara el equipo evalúa tu caso.') + cierra };
  }

  // 17-dic (ítem 854): asegurar una fecha o cómo llega la carga. Se cambia solo esa oración; con condición (según volumen, si confirmas…) pasa.
  const DIA = '(?:hoy|manana|lunes|martes|miercoles|jueves|viernes|sabado|domingo|mismo dia|fecha|today|tomorrow|monday|tuesday|wednesday|thursday|friday|saturday|sunday|same day|deadline|(?:en|dentro de|in|within) (?:menos de |less than |unos |about |solo |just |only )?(?:\\d+|una?|dos|tres|cuatro|cinco|one|two|three|four|five)(?:\\s?(?:a|o|to|or|-)\\s?(?:\\d+|una?|dos|tres|cuatro|cinco|one|two|three|four|five))?\\s(?:[\\w]+\\s)?(?:dias?|horas?|hs|semanas?|days?|hours?|weeks?)\\b|el (?:dia )?\\d{1,2}\\b(?!\\s?(?:%|[ap]\\.?m|[x:°]))|(?:by|on) (?:the |(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]* )\\d{1,2}(?:st|nd|rd|th)?\\b)';
  const FECHA = new RegExp('\\b(?:podemos|tendremos|tendras|estara|estaran|entregamos|entregaremos|llegara|aseguramos|garantizamos|we can|we will|we\'ll|it will|it\'ll|will be|you\'ll)\\b[^.!?]{0,60}\\b(?:list[oa]s?|entreg\\w*|llegara|ready|deliver\\w*|done|arrive|pick(?:ing)?[- ]?(?:it |them )?up|recog\\w*|retir\\w*|recolect\\w*|buil[dt]|fabric\\w*|crate)\\b[^.!?]{0,30}\\b' + DIA + '(?!\\w)|\\b(?:(?:te|se) (?:lo |la |los |las )?(?:entregamos|entregaremos|llevamos)|entregaremos|llegaran?)\\b[^.!?]{0,30}\\b' + DIA + '(?!\\w)');
  const LLEGA = /\bllegaran?\b[^.;:!?]{0,60}(?:\bsegur[oa]s?\b|a tiempo|puntual|\bintact|sin (?:\w+ )?(?:demora|retraso|atraso|dano|problema)|perfect[oa]s? (?:condiciones|estado)|buen(?:as|) (?:estado|condiciones))|\b(?:will|'ll) (?:\w+ )?(?:arrive|reach|get there|be there)\b[^.;:!?]{0,60}(?:\bsafe|on time|on schedule|\bintact|undamaged|without (?:any )?(?:delay|damage|issue)|(?:perfect|good) condition)|\b(?:ensur\w+|guarante\w+|promis\w+|asegur(?:a|amos|ando)|garantiz(?:a|amos|ando)|prometemos)\b[^.;:!?]{0,60}(?:\btimely\b|on[- ]time|on schedule|\bsafe(?:ly)? (?:and \w+ )?(?:arrival|delivery)|\barriv|\blleg(?:a|ue|ada)|entregas? (?:segur|puntual|a tiempo))|\bkeep\w* (?:\w+ ){0,3}on schedule\b/;
  const CONDICION = /\bdepend|\bsegun\b|\bsujet|especialista|vendedor|\bsi (?:confirmas|la orden|el pedido)|\bif (?:you |the order |your order )?\w*\s?confirm|\bsubject to\b|specialist|\bcotizaci|\bquote|\bantes de las\b|\bbefore \d/;
  // 18-dic (ítem 859): «hacemos entregas el mismo día» / «we can build it the same day» sin condición.
  const MDM = /\b(?:mismo dia|hoy mismo|same[- ]day)\b/;
  const esMD = f => MDM.test(f) && !/respond|contest|reply|answer|respuesta|contact|\bllam|\bcall\b|escrib|\bwrite/.test(f);
  // 18-dic (ítem 861): una hora (9 am, 5:00 p. m., 17:00) que no figura en los datos de la empresa: esa oración se cambia.
  const HORA = /\b(\d{1,2})(?:[:.](\d{2}))?\s?(a\.?\s?m\.?|p\.?\s?m\.?)(?![a-z])|\b([01]?\d|2[0-3]):([0-5]\d)\b(?!\s?(?:%|x))/g;
  const horas = f => [...f.matchAll(HORA)].map(x => {
    let h = +(x[1] || x[4]); const min = x[2] || x[5] || '00';
    if (x[3]) { if (/p/.test(x[3]) && h < 12) h += 12; if (/a/.test(x[3]) && h === 12) h = 0; }
    return h + ':' + min; });
  const horasDatos = new Set(horas(plano(o.datosEmpresa)));
  let cambio = false;
  const enIngles = /\b(?:the|your|you|we|our|will)\b/.test(m) && !/\b(?:el|la|los|que|tu|para|con|por)\b/.test(m); // el idioma del propio mensaje
  const nuevo = String(msg || '').split(/((?<=[.!?])(?<!(?:^|\s)[apAP]\.)\s+|\n+)/).map((p, i) => {
    const f = plano(p);
    if (!(i % 2) && p && !/\?\s*$/.test(f) && horas(f).some(x => !horasDatos.has(x))) {
      if (cambio) return '';
      cambio = 'horario';
      return enIngles ? 'The team will confirm those hours with you.' : 'Ese horario te lo confirma el equipo.';
    }
    if (i % 2 || !p || /\?\s*$/.test(f) || CONDICION.test(f) || !(FECHA.test(f) || LLEGA.test(f) || esMD(f))) return p;
    const md = !FECHA.test(f) && !LLEGA.test(f);
    const plazo = (f.match(/\b\d+(?:\s?(?:a|o|to|or|-)\s?\d+)?\s(?:\w+\s)?(?:dias?|horas?|semanas?|days?|hours?|weeks?)\b/) || [])[0];
    if (plazo && plano(o.datosEmpresa).includes(plazo)) return p; // ese plazo está en los datos de la empresa
    const hit = f.match(FECHA) || f.match(LLEGA) || f.match(MDM), antesNo = f.slice(0, hit.index + (md ? hit[0].length : 12));
    if (NO.test(antesNo)) return p;
    if (cambio) return '';
    cambio = true;
    if (md) return enIngles ? 'Same-day delivery is possible depending on volume and on when you confirm the order (for example, before 10 am); the team will confirm the exact date with you.'
      : 'Podemos entregar el mismo día según el volumen y la hora en que confirmes el pedido (por ejemplo, antes de las 10 am); la fecha exacta te la confirma el equipo.';
    return enIngles ? 'Timing depends on volume and on when you confirm the order, so the team will confirm the exact date with you.'
      : 'El plazo depende del volumen y de cuándo confirmes el pedido; la fecha exacta te la confirma el equipo.';
  }).join('').replace(/[ \t]{2,}/g, ' ').trim();
  if (cambio) return { ...igual, motivo: cambio === 'horario' ? 'horario' : 'plazo', msg: nuevo };
  return igual;
}
