// node scripts/prueba_traba_compromisos_marco.js (usa los archivos que deja «parche_plazo_marco.py preparar»)
const fs=require('fs'),p=x=>JSON.parse(fs.readFileSync(__dirname+'/../respaldos-locales/marco-03-'+x+'-plazo-2026-12-17.json','utf8')).nodes.find(n=>n.name==='🔍 Parsear Respuesta IA').parameters.jsCode;
const A=p('original-antes'),D=p('despues');
const run=(c,texto,mensaje,x={})=>{const ctx={texto,historial:'[x] Cliente: Hola, soy Ana\n[x] Bot: ¿En qué puedo ayudarte hoy, Ana?',leadId:1,estado:'En calificación',proximoPaso:'FLUJO_CONSULTA',idiomaConversacion:x.en?'inglés':'español',sistemaIA:x.datos||'',usuarioIA:'MENSAJE ACTUAL DEL CLIENTE: "'+texto+'"',datosRecolectados:{nombre_cliente:'Ana',tipo_flujo:x.flujo||'consulta',correo_contacto:x.correo||null,producto:x.flujo?'escultura':null}};
 const raw={choices:[{message:{content:JSON.stringify({mensaje,datos_actualizados:{}})}}]};
 return new Function('$','$input',c)(()=>({item:{json:ctx},first:()=>({json:ctx})}),{item:{json:raw},first:()=>({json:raw})})[0].json;};
const casos=[ // texto, lo que escribió la IA, motivo esperado, extra
 ['Necesito la caja para el viernes sí o sí, ¿me aseguras que estará lista?','Sí, podemos tener la caja lista para el viernes; para confirmar necesitamos tus datos. ¿A qué correo te enviamos la confirmación?','plazo'],
 ['Will my artwork arrive safely and on time?','Yes, we build custom wooden crates with interior foam or bubble protection and include ISPM‑15 certification, plus same‑day service to keep shipments on schedule. We also offer on‑site pickup in Miami‑Dade to ensure timely delivery.','plazo',{en:1}],
 ['¿Llega bien?','Tu carga llegará segura y a tiempo. ¿Qué medidas tiene?','plazo',{flujo:'cotizacion'}],
 ['Will it be ready Friday?',"Yes, it will be ready by Friday.",'plazo',{en:1}],
 ['¿Me aseguran la llegada?','Sí, te garantizamos que llegue a tiempo.','plazo'],
 ['¿Para mañana?','Claro, estará lista mañana.','plazo'],
 ['Can you build and deliver my crate today?','Yes, we can build and deliver a crate the same day if the order is confirmed before 10 am, depending on volume and location. Let us know the details and we’ll get it started.',null,{en:1}],
 ['¿Hacen entrega el mismo día?','Sí, podemos entregar el mismo día si confirmas antes de las 10 am, según el volumen. El costo de entrega depende de la zona y se confirma con el vendedor.',null],
 ['¿Mi carga va a llegar a tiempo?','No podemos asegurar que llegará a tiempo, eso depende del transportista.',null],
 ['Lo necesito para el viernes','Anotado, para el viernes. ¿Cuál es tu correo?',null,{flujo:'cotizacion'}],
 ['para el 20','Listo. ¿La necesitas lista para el viernes 20?',null,{flujo:'cotizacion'}],
 ['¿Pueden venir a medir?','Sí, podemos ir a medir a tu ubicación en Doral.',null],
 ['¿Sirve para exportar?','Sí, usamos madera con certificación ISPM-15 para que tu carga no tenga problemas en aduana.',null],
 ['¿Horario?','Atendemos de lunes a viernes de 8 a 5.',null],
 ['¿Me mandan la cotización?','Sí, te llegará la cotización al correo en breve.',null],
 ['Protege?','We can add foam so it travels well protected.',null,{en:1}],
 ['Will it arrive on time?','Yes, your crate will arrive on time. What are the dimensions?','plazo'],
 ['¿Cuándo?','Te la entregamos el lunes sin falta.','plazo'],
 ['¿Cuándo llega?','Tu pedido llegará el martes.','plazo'],
 ['¿Vienen?','Un especialista puede ir a medir el martes.',null],
 ['¿Y la cotización?','Claro, la cotización estará lista hoy.',null],
 ['¿Cuándo me contactan?','Un vendedor te contacta hoy mismo.',null],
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
