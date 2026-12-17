// node scripts/prueba_sujeto_promesas.js [posts.json]  (usa los archivos que deja «parche_sujeto_promesas.py preparar»)
// Con posts.json (lista de textos publicados) muestra además qué frases frena ahora que antes pasaban.
const fs=require('fs'),R=__dirname+'/../respaldos-locales/';
const fn=(f,x,n)=>{const c=JSON.parse(fs.readFileSync(R+f+'-'+x+'-sujeto-2026-12-17.json','utf8')).nodes.find(k=>k.name===n).parameters.jsCode;return new Function(c.slice(0,c.indexOf('const leer ='))+'return revisar;')();};
const DAT='Garantizando un diseño 100% personalizado y madera certificada ISPM-15. Entregas el mismo día, puntualidad, sin costos ocultos.';
const V=[];for(const n of ['🛡️ Revisar Promesas','🛡️ Revisar Corrección'])for(const f of ['content-ai','reels-ai'])V.push({f,n,run:(x,t,d=DAT)=>f==='content-ai'?fn(f,x,n)({mensaje:t},{empresa_descripcion:d}):fn(f,x,n)({cuerpo:t},{groqBody:{messages:[{content:'TEMA DEL REEL:'+d+'\nReglas del formato Reel:'}]}})});
const casos=[ // frase, ¿debe frenar?, datos propios del caso
 ['Our same‑day delivery from Doral guarantees you won’t wait, and our transparent pricing means no hidden costs.',1],
 ['Our same‑day delivery from Doral / Miami, Florida guarantees you won’t wait, and our transparent pricing means no hidden costs.',1],
 ['With same-day delivery, Acme Crates guarantees a 100% custom design.',0],
 ['Our same‑day delivery guarantees your equipment is ready when you are.',1],
 ['Our same‑day delivery from Doral ensures you never miss a shipping window.',1],
 ['Our 100% tailored designs, ISPM-15 certified wood, and same‑day delivery guarantee that your cargo arrives protected and on schedule.',1],
 ['Our same‑day delivery guarantees your fragile equipment reaches its destination on schedule.',1],
 ['Our same‑day delivery service in Doral/Miami guarantees that your project stays on schedule.',1],
 ['Nuestra entrega el mismo día garantiza que no esperes.',1],
 ['Las entregas el mismo día garantizan tu tranquilidad.',1],
 ['We guarantee punctual same‑day delivery, so you never miss a shipping deadline.',1],
 ['Garantizamos entregas el mismo día en Doral.',1],
 ['We offer same-day delivery, depending on order volume.',0],
 ['Entregamos el mismo día según el volumen del pedido.',0],
 ['We offer same-day delivery and guarantee a 100% custom design.',0],
 ['Our same-day delivery eliminates waiting, while transparent pricing guarantees no hidden costs.',0],
 ['Our ISPM‑15 certified lumber guarantees compliance for national and international transport.',0],
 ['Diseños 100% a medida, garantizando que cada caja aproveche el espacio.',0],
 ['Every delivery is packed in wood that guarantees ISPM-15 compliance.',0],
 ['Never miss a post: follow us.',0],['Never miss our updates.',0],
 ['Our same-day delivery guarantees you won’t wait.',0,'We guarantee same-day delivery in Miami.'],
 ['Nuestra entrega el mismo día garantiza que no esperes.',0,'Nuestra entrega garantiza puntualidad.'],
 ['We guarantee delivery. '+'delivery guarantees '.repeat(5000),1],
];
let mal=0,tot=0;for(const v of V)for(const [t,e,d] of casos){tot++;const t0=Date.now(),r=v.run('despues',t,d),ms=Date.now()-t0;if(!!r.length!==!!e||ms>1500){mal++;console.log('MAL',v.f,v.n,ms+'ms',t.slice(0,120),JSON.stringify(r).slice(0,200));}}
console.log(tot-mal+'/'+tot+' bien');
if(process.argv[2])(async()=>{const g=async p=>{const j=await(await fetch('https://apigrowth.mdarthurdigital.com/api/n8n/companies/1'+p)).json();return j.data||j};const e=await g(''),s=await g('/productos-servicios'),P=JSON.parse(fs.readFileSync(process.argv[2]));
 const ctx={empresa_descripcion:e.description,empresa_propuesta_valor:e.value_proposition,servicios_resumen:s},A=fn('content-ai','antes','🛡️ Revisar Promesas'),D=fn('content-ai','despues','🛡️ Revisar Promesas');let a=0,d=0;
 for(const p of P){const x=A({mensaje:p},ctx).map(y=>y.frase),y=D({mensaje:p},ctx);a+=x.length;d+=y.length;for(const z of x)if(!y.some(k=>k.frase===z))console.log('DEJÓ DE FRENAR:',z);for(const z of y)if(!x.includes(z.frase))console.log('nuevo:',z.por,'|',z.frase);}
 console.log(P.length+' posts publicados | frases frenadas: antes '+a+', ahora '+d);process.exitCode=mal?1:0;})();else process.exit(mal?1:0);
