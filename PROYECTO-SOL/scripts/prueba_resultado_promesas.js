// node scripts/prueba_resultado_promesas.js [posts.json]  (usa lo que deja «parche_resultado_promesas.py preparar»)
// Con posts.json (lista de textos publicados) muestra qué frases frena ahora que antes pasaban.
const fs=require('fs'),R=__dirname+'/../respaldos-locales/';
const fn=(f,x,n)=>{const c=JSON.parse(fs.readFileSync(R+f+'-'+x+'-resultado-2026-12-17.json','utf8')).nodes.find(k=>k.name===n).parameters.jsCode;return new Function(c.slice(0,c.indexOf('const leer ='))+'return revisar;')();};
const DAT='Garantizando un diseño 100% personalizado y madera certificada ISPM-15. Entregas el mismo día, puntualidad, sin costos ocultos.';
const V=[];for(const n of ['🛡️ Revisar Promesas','🛡️ Revisar Corrección'])for(const f of ['content-ai','reels-ai'])for(const x of ['despues'])V.push({f,n,g:fn(f,x,n)});
const run=(v,t,d)=>v.f==='content-ai'?v.g({mensaje:t},{empresa_descripcion:d}):v.g({cuerpo:t},{groqBody:{messages:[{content:'TEMA DEL REEL:'+d+'\nReglas del formato Reel:'}]}});
const casos=[
 ['Diseñamos cajas a medida para que tu carga llegue segura y a tiempo.',1],['Tu envío: para que tus productos lleguen intactos.',1],
 ['Usamos madera certificada para asegurar que tus productos llegan a su destino en perfectas condiciones.',1],
 ['We deliver same-day service so your equipment arrives on time and protected.',1],['Your cargo will reach its destination without delays.',1],
 ['Our same‑day delivery ensures your fragile items are secured and ready to ship without delay.',1],['Our same-day delivery ensures your cargo is ready.',1],
 ['Ofrecemos entregas el mismo día, asegurando que su proyecto siga su ritmo sin demoras.',1],['Tu paquete: con nosotros verás que llegará a tiempo.',1],
 ['Madera certificada, asegurando que cada detalle cumpla con los requisitos internacionales.',0],['Heat treated wood meets ISPM-15, ensuring your cargo complies with regulations.',0],
 ['A custom design ensures maximum protection during transport.',0],['Solicita tu cotización ahora y asegura tu carga.',0],
 ['¿Quieres que tu carga llegue segura?',0],['Te ayudamos a que tu carga llegue segura.',0],['Cómo lograr que tu carga llegue a tiempo.',0],
 ['Learn how to make sure your cargo arrives safely.',0],['If your cargo does not arrive on time, you lose money.',0],['Evita que tu carga no llegue a tiempo por papeles.',0],
 ['Diseñamos cajas para proteger tu carga durante el transporte.',0],['Our crates protect your cargo during transport.',0],
 ['You arrive on time to your appointment and leave relaxed.',0],['Llega a tiempo a tu cita y relájate.',0],['Safe and certified wood.',0],['Reach us on Instagram, we answer on schedule.',0],
 ['Para que tu pedido llegue a tiempo.',0,'Cada pedido sale con seguimiento para que tu compra llegue a tiempo.'],['Para que tu pedido llegue intacto.',1,'Cada pedido sale para que tu compra llegue a tiempo.'],
 ['que llegue '.repeat(9000)+'segura',-1],['ensure same-day delivery ensures '.repeat(3000),-1],['arrives '.repeat(12000)+'on time',-1],
];
let mal=0,tot=0;for(const v of V)for(const [t,e,d=DAT] of casos){tot++;const t0=Date.now(),r=run(v,t,d),ms=Date.now()-t0;if((e>=0&&!!r.length!==!!e)||ms>2000){mal++;console.log('MAL',v.f,v.n,ms+'ms',t.slice(0,110),JSON.stringify(r).slice(0,200));}}
console.log(tot-mal+'/'+tot+' bien');
if(process.argv[2])(async()=>{const g=async p=>{const j=await(await fetch('https://apigrowth.mdarthurdigital.com/api/n8n/companies/1'+p)).json();return j.data||j};const e=await g(''),s=await g('/productos-servicios'),P=JSON.parse(fs.readFileSync(process.argv[2]));
 const ctx={empresa_descripcion:e.description,empresa_propuesta_valor:e.value_proposition,servicios_resumen:s},A=fn('content-ai','antes','🛡️ Revisar Promesas'),D=fn('content-ai','despues','🛡️ Revisar Promesas');let a=0,d=0,pa=0,pd=0;const vis=new Set();
 for(const p of P){const x=A({mensaje:p},ctx).map(y=>y.frase),y=D({mensaje:p},ctx);a+=x.length;d+=y.length;pa+=!!x.length;pd+=!!y.length;for(const z of x)if(!y.some(k=>k.frase===z))console.log('DEJÓ DE FRENAR:',z);for(const z of y)if(!x.includes(z.frase)&&!vis.has(z.frase)){vis.add(z.frase);console.log('nuevo:',z.por,'|',z.frase);}}
 console.log(P.length+' publicados | frases: antes '+a+', ahora '+d+' | posts con alguna: '+pa+' -> '+pd);process.exitCode=mal?1:0;})();else process.exit(mal?1:0);
