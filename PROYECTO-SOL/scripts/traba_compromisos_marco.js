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
  return igual;
}
