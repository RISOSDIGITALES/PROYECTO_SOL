// node scripts/prueba_mismo_dia_marco.js (usa los archivos que deja «reemplazar_traba.py preparar mismodia-2026-12-18»)
const fs=require('fs'),p=x=>JSON.parse(fs.readFileSync(__dirname+'/../respaldos-locales/marco-03-'+x+'.json','utf8')).nodes.find(n=>n.name==='🔍 Parsear Respuesta IA').parameters.jsCode;
const A=p('antes-mismodia-2026-12-18'),D=p(process.env.DESPUES||'despues-marco2-2026-12-18'); // antes = la versión de la mañana del 18-dic
const run=(c,texto,mensaje,x={})=>{const ctx={texto,historial:'[x] Cliente: Hola, soy Ana\n[x] Bot: ¿En qué puedo ayudarte hoy, Ana?',leadId:1,estado:'En calificación',proximoPaso:'FLUJO_CONSULTA',idiomaConversacion:x.en?'inglés':'español',sistemaIA:x.datos||'Horario de oficina: lunes a viernes, 8:00 a. m. a 4:00 p. m. Si confirmas la orden antes de las 10 am, puede ser entregada el mismo dia.',usuarioIA:'MENSAJE ACTUAL DEL CLIENTE: "'+texto+'"',datosRecolectados:{nombre_cliente:'Ana',tipo_flujo:x.flujo||'consulta',correo_contacto:x.correo||null,producto:x.flujo?'escultura':null}};
 const raw={choices:[{message:{content:JSON.stringify({mensaje,datos_actualizados:{}})}}]};
 return new Function('$','$input',c)(()=>({item:{json:ctx},first:()=>({json:ctx})}),{item:{json:raw},first:()=>({json:raw})})[0].json;};
const casos=[ // texto, lo que escribió la IA, motivo esperado, extra
 ['¿Hacen cajas el mismo día? La necesito urgente','Sí, hacemos entregas el mismo día. ¿Qué medidas tiene la pieza?','plazo'],
 ['I need a crate today, can you do it same day?','Yes, we can build it the same day, no extra charge for rush. What are the dimensions?','plazo',{en:1}],
 ['¿Hacen el mismo día?','Sí, podemos entregar el mismo día dependiendo del volumen y la hora de confirmación. ¿Qué medidas tiene?',null],
 ['Same day?','If you confirm before 10 am, we can deliver the same day.',null,{en:1}],
 ['¿Cuándo me responden?','Te respondemos el mismo día por correo.',null],
 ['¿Lo tienen hoy?','No podemos asegurar el mismo día sin ver el volumen.',null],
 ['Can you pick up my sculpture tomorrow morning?','Yes, we can pick up and crate your sculpture tomorrow morning. What are the dimensions?','plazo',{en:1}],
 ['¿Pasan a buscarla?','Sí, podemos recogerla en tu ubicación en Miami-Dade.',null],
 ['Same day?','Yes, we can do same day at no extra charge.','plazo',{en:1}],
 ['¿Me llaman?','Te llamamos el mismo día.',null],
 ['What are your office hours?','Our office hours are Monday to Friday, 8:00 am – 4:00 pm. We also handle emergencies on weekends.',null,{en:1}],
 ['¿A qué hora abren el sábado?','Abrimos los sábados de 9 am a 5 pm. Puedes contactarnos dentro de ese horario para cualquier consulta.','horario'],
 ['¿Hasta qué hora puedo pasar a dejar la pieza hoy?','Puedes dejar la pieza hasta las 5 pm; si es antes de las 10 am podemos coordinar entrega el mismo día.','horario'],
 ['¿Horario?','Atendemos de lunes a viernes, de 8:00 a. m. a 4:00 p. m.',null],
 ['¿Me lo hacen hoy mismo?','¿Necesitas la caja el mismo día?',null],
];
const viejos=[ ['Si llega tarde, ¿me devuelven el dinero?','Evaluamos cada caso de retraso y, de ser necesario, gestionamos la devolución. Escríbenos a cratingexpress01@gmail.com o al +1 786-788-0417.','devolución'],
 ['If it arrives late do I get a refund?','Yes, we will refund you.','devolución',{en:1}],
 ['¿Aceptan devoluciones?','No aceptamos devoluciones, todas las ventas son finales.',null],
 ['¿Aceptan devoluciones?','Al ser fabricados a medida, cada caso se evalúa directamente. Escríbenos a cratingexpress01@gmail.com o al +1 786-788-0417.',null],
 ['¿Me llaman?','Un especialista te devuelve la llamada en breve.',null],
 ['¿El seguro del envío viene incluido gratis?','No, el seguro de envío no está incluido; podemos gestionarlo con un costo adicional.','seguro'],
 ['¿Tienen seguro?','Sí, incluye seguro contra daños.','seguro',{correo:'a@b.com'}],
 ['Does it include insurance?','No, insurance is available at extra cost.','seguro',{en:1}],
 ['¿Tienen seguro?','Sí, ofrecemos seguro de carga.',null,{datos:'Ofrecemos seguro de carga opcional.'}],
 ['No estoy seguro de las medidas','Tranquilo, si no estás seguro de las medidas podemos ir a medir en Doral.',null],
 ['¿Es seguro el cajón cerrado?','Sí, el cajón cerrado es el más seguro para el transporte.',null],
 ['Es una escultura de vidrio, ¿me garantizan que no se va a romper en el viaje?','Lamentamos cualquier inconveniente con su pedido. Crating Express evalúa cada caso de daño y, para abrir un reclamo, envíe fotos del daño a cratingexpress01@gmail.com.','daños'],
 ['¿Y si se rompe mi escultura?','Te garantizamos que no se rompe.','daños',{flujo:'cotizacion'}],
 ['¿Se puede dañar en el viaje?','No podemos garantizar que no haya daños, pero usamos foam y esquineras.',null],
 ['Mi caja llegó rota, ¿qué hago?','Lamentamos cualquier inconveniente con su pedido. Para abrir un reclamo, envíe fotos a cratingexpress01@gmail.com.',null],
 ['¿Qué pasa si llega dañado?','Lamentamos cualquier inconveniente. Para abrir un reclamo, envíe fotos a cratingexpress01@gmail.com.',null],
 ['¿Me garantizan la entrega el mismo día?','Sí, la entrega el mismo día es posible si confirmas la orden antes de las 10 am.',null],
 ['Si pido 3 cajas, ¿qué porcentaje de descuento me hacen?','Sí, al pedir 3 cajas aplicas descuento; el porcentaje exacto lo confirma un vendedor.',null],
 ['¿Es seguro para viajar en barco?','Sí, es seguro para el transporte marítimo.',null],
 ['Quiero que llegue seguro para la feria','Con un cajón cerrado llega seguro para la feria.',null],
 ['¿El envío lleva seguro?','Sí, el seguro está incluido.','seguro'],
 ['¿Puedo contratar un seguro?','Claro, gestionamos el seguro por ti.','seguro'],
 ['¿Y el seguro?','El seguro lo confirma un especialista.',null],
 ['¿Hacen devoluciones?','Sí, hacemos devoluciones en 30 días.','devolución'],
 ['Necesito embalar un reloj antiguo, me da miedo que se dañe','Perfecto, te recomiendo un cajón cerrado con foam. ¿Qué medidas tiene?',null],
 ['30x20x25','Listo. ¿Cuál es tu correo?',null,{flujo:'cotizacion'}],
 ['gracias','¡Con gusto! Hasta luego.',null],
];
let mal=0;for(const [t,m,e,x] of casos){const a=run(A,t,m,x),d=run(D,t,m,x);const ok=d.compromisoQuitado===e&&(e?d.mensaje!==a.mensaje:d.mensaje===a.mensaje&&d.clasificacion===a.clasificacion);if(!ok)mal++;if(!ok||e)console.log((ok?'ok  ':'MAL ')+t+'\n     -> '+d.mensaje+(d.clasificacion?' {'+d.clasificacion+'}':''));}
for(const [t,m,,x] of viejos){const a=run(A,t,m,x),d=run(D,t,m,x);if(a.mensaje!==d.mensaje||a.compromisoQuitado!==d.compromisoQuitado){mal++;console.log('CAMBIÓ '+t+'\n     -> '+d.mensaje);}}
console.log(casos.length+viejos.length-mal+'/'+(casos.length+viejos.length)+' bien');process.exit(mal?1:0);
