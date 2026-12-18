// 16-dic (ítem 835): control de promesas de la plataforma G54 (Community AI y Sales AI).
// La IA no puede prometer una garantía, algo gratis, un descuento, una promoción o devolver el dinero
// si los datos de la empresa no lo dicen SOBRE LO MISMO. Si lo hace, esa oración se cambia por un aviso
// de que lo confirma el equipo (los enlaces de la oración se conservan). Sin llamadas extra de IA.
// Multiempresa: no hay ningún dato de un cliente acá.
function quitarPromesasNoAutorizadas(msg, fuentes) {
  if (!msg) return { msg, cambiado: false, quitadas: [] };
  const plano = t => String(t || '').replace(/[‐-―−]/g, '-').replace(/[  ]/g, ' ').replace(/[‘’]/g, "'");
  const NEG = /(?:\b(?:no|not|nunca|never|cannot|tampoco|ning[uú]n[oa]?)\b|n't\b)[^,;:.!?]{0,45}$/i;
  const TIPOS = {
    'una garantía': /\bgarantiz\w+|\bguarante(?:e|es|ed|eing)\b|\b(?:con|tenemos|ofrecemos|damos|incluye|tiene)\s+(?:una\s+)?garant[ií]a|\b(?:with|have|offer|includes?)\s+(?:an?\s+)?(?:\w+\s+)?(?:guarantee|warranty)/gi,
    'algo gratis': /\bgratis\b|\bgratuit[oa]s?\b|\bsin (?:ning[uú]n )?(?:cargo|costo|coste)s?\b(?!\s+ocult)|\bno (?:extra |additional )?(?:charge|cost|fee)s?\b|\bno (?:tienen?|hay|llevan?|genera|aplica|te cobramos|cobramos)\s+(?:ning[uú]n |un )?(?:cargo|costo|coste|recargo)s?\b(?!\s+ocult)|\bno (?:te |le |les )?cobramos (?:por |el |la )*(?:env[ií]o|entrega|retiro|recogida|recolecci[oó]n|transporte|pick-?up|instalaci[oó]n|almacenaje)|\b(?:don't|do not|never) charge (?:extra )?for\b|\bfree of charge\b|\bfor free\b|\b(?:is|are|it's|completely|totally|absolutely)\s+free\b(?!\s+(?:to|of|from)\b)|\bfree\s+(?:\w+\s+)?(?:shipping|delivery|pick-?up|storage|installation|service)\b/gi,
    'un descuento': /\bdescuentos?\b|\brebajas?\b|\bdiscount(?:s|ed)?\b/gi,
    'una promoción': /\bpromoci(?:ó|o)n(?:es)?\b|\bofertas? (?:especial|limitada)\w*|\bspecial offers?\b|\bpromotions?\b|\b2x1\b/gi,
    'devolver el dinero': /\b(?:te|le|les|se)\s+(?:lo\s+)?(?:devolvemos|reembolsamos|devuelve|reembolsa)\b|\bdevoluci[oó]n (?:total|completa|del dinero)|\breembolso (?:total|completo)|\b(?:full|complete) refund\b|\bmoney[- ]back\b|\bwe(?:'ll| will| can)? refund\b/gi,
    // 17-dic (ítem 846): afirmar cuándo o cómo va a llegar algo. «Para que llegue segura» (propósito) no se toca.
    'cómo o cuándo llega': /\b(?:llegar[áa]n?|(?:asegur|promet)\w+\s+(?:de\s+)?que[^.;:!?]{0,50}?\blleg\w+)[^.;:!?]{0,60}?(?:\bsegur[oa]s?\b|a tiempo|puntual|\bintact[oa]s?\b|sin (?:\w+ )?(?:demoras?|retrasos?|atrasos?|daños?|contratiempos|problemas)|perfect[oa]s? (?:condiciones|estado))|(?:\bwill|'ll)\s+(?:\w+\s+)?(?:arrive|reach|get there|be there)\b[^.;:!?]{0,60}?(?:\bsafe(?:ly)?\b|on time|on schedule|\bintact\b|undamaged|without (?:any )?(?:delays?|damage|issues?)|perfect condition)|\b(?:same[- ]day|mismo d[ií]a)\b[^.,;:!?]{0,40}\b(?:ensures?|asegura)\b|\b(?:ensur\w+|assur\w+|asegur(?:a|amos|ando|o)|promis\w+|prometemos)\b[^.;:!?]{0,60}?(?:\btimely\b|\bpunctual|on[- ]time|\bsafe(?:ly)? (?:and \w+ )?(?:arrival|delivery)|\barriv\w+[^.;:!?]{0,40}?(?:\bsafe|\bintact)|(?:entrega|llegada)s? (?:segur|puntual|a tiempo|sin )|\bllegada\b)/gi,
    // 17-dic (ítem 855): asegurar una fecha concreta. Con condición («si confirmas», «depende») o si es una cotización, pasa.
    'una fecha': /(?:\b(?:podemos|tendremos|tendr[aá]s|estar[aá]n?|te (?:lo |la |los |las )?tenemos|we can|we will|we'll|will|it'll|you'll)(?![\wáéíóú])[^.!?]{0,60}?(?:\blist[oa]s?\b|\bentreg\w*|\bready\b|\bdeliver\w*|\bdone\b|\bfinished\b|\barrive\b|\bpick(?:ing)?[- ]?(?:it |them )?up\b|\brecog\w*|\bretir\w*|\brecolect\w*|\bbuil[dt]\b|\bfabric\w*|\bcrate\b)|\b(?:(?:te|se) (?:lo |la |los |las )?(?:entregamos|entregar?emos|llevamos)|entregaremos|llegar[aá]n?)(?![\wáéíóú]))[^.!?]{0,30}?\b(?:(?:hoy|ma[ñn]ana|lunes|martes|mi[eé]rcoles|jueves|viernes|s[aá]bado|domingo|today|tomorrow|(?:mon|tues|wednes|thurs|fri|satur|sun)day)\b|(?:en|dentro de|in|within) (?:menos de |less than |unos |about |solo |just |only )?(?:\d+|una?|dos|tres|cuatro|cinco|one|two|three|four|five)(?:\s?(?:a|o|to|or|-)\s?(?:\d+|una?|dos|tres|cuatro|cinco|one|two|three|four|five))?\s(?:[\wáéíóú]+\s)?(?:d[ií]as?|horas?|hs|semanas?|days?|hours?|weeks?)\b|el (?:d[ií]a )?\d{1,2}\b(?!\s?(?:%|[ap]\.?m|[x:°]))|(?:by|on) (?:the |(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]* )\d{1,2}(?:st|nd|rd|th)?\b)/gi,
  };
  // Una fecha con condición no es una promesa
  const CONDICION = /depend|seg[uú]n|sujet|\bsi (?:confirm|nos|la|el|tu|hay)|\bif\b|subject to|cotizaci|presupuesto|\bquote|\bestimate|confirm(?:a|ar[aá]|en|amos)\b|disponib|availab|puedes|you can/i;
  // Sobre qué es la promesa. «El mismo día» va aparte: «sin cargo por urgencia» no significa envío gratis.
  const URG = /mismo d[ií]a|urgen|same[- ]day|\brush\b|expedit/i;
  const TEMAS = [
    ['cotización', /cotiza|presupuesto|estimado|consulta|asesor|\bquotes?\b|\bestimates?\b|consultation/i],
    ['plazo', /plazo|puntual|a tiempo|atras|retras|deadline|on[- ]time|punctual|entreg|deliver/i],
    ['transporte', /entreg|env[ií]o|retir|recog|recolec|transporte|deliver|shipping|pick-?up/i],
    ['daños', /dañ|romp|rotur|intact|damage|break|broken/i],
    ['instalación', /instala|install/i],
    ['almacenaje', /almacen|storage/i],
    ['ir al lugar', /on-?site|a domicilio|en tu (?:ubicaci[oó]n|casa|zona)|visita|ir a medir|at your (?:location|place|home)/i],
    ['dinero', /dinero|devol|reembols|money|refund/i],
  ];
  const temasDe = (f, tipo) => {
    if (tipo === 'algo gratis' && URG.test(f)) return ['urgencia'];
    return TEMAS.filter(([n, r]) => r.test(f) && !(n === 'plazo' && tipo === 'algo gratis') && !(n === 'transporte' && tipo === 'una garantía')).map(([n]) => n);
  };
  const afirma = (f, re) => [...f.matchAll(re)].some(m => /^no\b/i.test(m[0]) || !NEG.test(f.slice(0, m.index)));
  const trozos = t => plano(t).split(/(?<=[.!?])(?<!(?:^|\s)[apAP]\.)\s+|\n+/).filter(Boolean);
  // Las reglas del tipo «nunca ofrezcas descuentos» no cuentan como dato de la empresa
  const datos = trozos(fuentes).filter(l => !/\bnunca\b|\bnever\b|\bno (?:prometas|inventes|ofrezcas|digas|des)\b|\bdo not\b|\bdon't\b/i.test(l));
  const CIFRA = { un: 1, una: 1, one: 1, dos: 2, two: 2, tres: 3, three: 3, cuatro: 4, four: 4, cinco: 5, five: 5 };
  const plazosDe = f => [...f.matchAll(/\b(?:\d+|una?|dos|tres|cuatro|cinco|one|two|three|four|five)(?:\s?(?:a|o|to|or|-)\s?(?:\d+|una?|dos|tres|cuatro|cinco|one|two|three|four|five))?\s(?:[\wáéíóú]+\s)?(?:d[ií]as?|horas?|hs|semanas?|days?|hours?|weeks?)\b/gi)].map(m => ({
    u: /d[ií]a|day/i.test(m[0]) ? 'd' : /hora|hs|hour/i.test(m[0]) ? 'h' : 's',
    n: (m[0].toLowerCase().match(/\d+|\b(?:una?|one|dos|two|tres|three|cuatro|four|cinco|five)\b/g) || []).map(x => CIFRA[x] || +x) }));
  const permitido = (frase, tipo, re) => {
    const temas = temasDe(frase, tipo);
    if (tipo === 'algo gratis' && temas.length === 1 && temas[0] === 'cotización') return true; // cotizar gratis no es una promesa
    if (tipo === 'una fecha') { // «en 3 días» vale si los datos dan ese mismo plazo (ítem 856)
      const p = plazosDe(frase);
      if (p.length) return p.every(x => datos.some(d => /plazo|entreg|list[oa]|produc|fabric|demora|tard|env[ií]|turnaround|ready|deliver|ship|lead time/i.test(d) && plazosDe(d).some(y => y.u === x.u && x.n.every(k => y.n.includes(k)))));
    }
    const enDatos = datos.filter(d => afirma(d, re));
    if (!enDatos.length) return false;
    if (tipo === 'un descuento' || tipo === 'una promoción') {
      const pct = (frase.match(/\d[\d.,]*\s?%/g) || []).map(x => x.replace(/\s/g, ''));
      return pct.every(p => datos.some(d => d.replace(/\s/g, '').includes(p)));
    }
    if (!temas.length) return enDatos.some(d => !temasDe(d, tipo).length); // sin tema claro: solo vale si los datos también lo dicen en general
    return temas.every(t => enDatos.some(d => temasDe(d, tipo).includes(t)));
  };
  // 18-dic (ítem 859): «el mismo día». Si algún dato de la empresa lo condiciona (volumen, hora, disponibilidad),
  // la respuesta lo tiene que condicionar también: se le agrega la condición. Si los datos no lo mencionan, se quita.
  const MD = /\b(?:same[- ]day|mismo d[ií]a|hoy mismo)\b/i;
  const MD_NO = /respond|contest|reply|answer|\bresponse|respuesta|contact|\bllam|\bcall\b|escrib|\bwrite/i;
  const MD_CRUDO = /\b(?:same[\s\-\u2010-\u2015]day|mismo\s+d[ií]a|hoy\s+mismo)\b/i; // sobre el texto sin normalizar (guiones y espacios raros)
  const COND_MD = /depend|seg[uú]n|sujet|\bsi (?:confirm|la orden|el pedido|nos|hay)|\bif\b|subject to|volum|antes de las|before \d|availability|disponibilidad/i;
  const esMD = f => MD.test(f) && !MD_NO.test(f) && afirma(f, new RegExp(MD.source, 'gi'));
  const mdDatos = datos.filter(esMD);
  const mdCondicionado = mdDatos.some(d => COND_MD.test(d));
  // 18-dic (ítem 860): una hora (8 am, 5:00 p. m., 17:00) que no figura en los datos de la empresa se quita.
  const HORA = /\b(\d{1,2})(?:[:.](\d{2}))?\s?(a\.?\s?m\.?|p\.?\s?m\.?)(?![a-z])|\b([01]?\d|2[0-3]):([0-5]\d)\b(?!\s?(?:%|x))/gi;
  const horas = f => [...f.matchAll(HORA)].map(m => {
    let h = +(m[1] || m[4]); const min = m[2] || m[5] || '00';
    if (m[3]) { if (/p/i.test(m[3]) && h < 12) h += 12; if (/a/i.test(m[3]) && h === 12) h = 0; }
    return h + ':' + min; });
  const horasDatos = new Set(horas(plano(fuentes))); // el texto entero: «8:00 a. m.» se partiría al cortar por oraciones
  const quitadas = [];
  const revisar = p => {
    const f = plano(p);
    const pregunta = /\?\s*$/.test(f);
    const por = Object.entries(TIPOS).filter(([t, re]) => !(pregunta && t !== 'algo gratis') && !(t === 'una fecha' && CONDICION.test(f)) && afirma(f, re) && !permitido(f, t, re)).map(([t]) => t);
    if (!pregunta && !mdDatos.length && esMD(f) && !COND_MD.test(f)) por.push('el mismo día');
    if (horas(f).some(x => !horasDatos.has(x))) por.push('un horario');
    return por;
  };
  const sinCondicionMD = p => { const f = plano(p); return !/\?\s*$/.test(f) && mdCondicionado && esMD(f) && !COND_MD.test(f); };
  const ingles = /\b(the|you|your|we|our|quote|thanks|please|is|are|will|yes)\b/i.test(msg)
    && !/\b(el|la|los|las|que|tu|te|nuestro|gracias|es|son|para|con|por)\b/i.test(msg);
  const aviso = ingles ? 'Our team will confirm that for you' : 'Ese punto te lo confirma nuestro equipo';
  let puesto = false;
  const partes = String(msg).split(/((?<=[.!?])(?<!(?:^|\s)[apAP]\.)\s+|\n+)/); // los separadores quedan, para no perder los saltos de línea
  const nuevo = partes.map((p, i) => {
    if (i % 2 || !p) return p;
    const por = revisar(p);
    if (!por.length && sinCondicionMD(p)) { // se agrega la condición al final de la parte que dice «el mismo día»
      quitadas.push({ frase: p.trim(), por: 'el mismo día sin condición' });
      const m = p.match(MD_CRUDO);
      if (!m) return p;
      const fin = p.slice(m.index).search(/[,;:—]|[.!](?=\s|$)|$/) + m.index;
      return p.slice(0, fin).replace(/\s+$/, '') + (/^same/i.test(m[0]) ? ' (depending on availability and when you confirm; our team will confirm it)' : ' (según la disponibilidad y la hora en que confirmes; te lo confirma nuestro equipo)') + p.slice(fin);
    }
    if (!por.length) return p;
    quitadas.push({ frase: p.trim(), por: por.join(' y ') });
    const links = (p.match(/https?:\/\/[^\s)<>"']+/g) || []).map(u => u.replace(/[.,;!?]+$/, ''));
    if (puesto) return links.join(' ');
    puesto = true;
    const saludo = (p.match(/^(?:hola|hello|hi|hey|buen[oa]s (?:d[ií]as|tardes|noches)|good (?:morning|afternoon|evening))\b[^,.!]{0,30}[,.!]/i) || [''])[0];
    const av = /,$/.test(saludo) && !ingles ? aviso.charAt(0).toLowerCase() + aviso.slice(1) : (/,$/.test(saludo) ? 'our' + aviso.slice(3) : aviso);
    return (saludo ? saludo + ' ' : '') + av + (links.length ? ': ' + links.join(' ') : '.');
  }).join('').replace(/[ \t]{2,}/g, ' ').trim();
  return quitadas.length ? { msg: nuevo, cambiado: true, quitadas } : { msg, cambiado: false, quitadas };
}
