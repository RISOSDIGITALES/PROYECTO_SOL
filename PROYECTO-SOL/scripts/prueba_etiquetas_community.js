// node scripts/prueba_etiquetas_community.js  (usa los archivos que deja «parche_etiquetas_community.py preparar»)
const fs=require('fs'),p=x=>JSON.parse(fs.readFileSync(__dirname+'/../respaldos-locales/community-ai-'+x+'-etiquetas-2026-12-17.json','utf8')).nodes.find(n=>n.name==='🔍 Parsear Respuesta Community AI').parameters.jsCode;
const A=p('antes'),D=p('despues'),WA='https://wa.me/17867880417';
const run=(c,m,t)=>{const raw={choices:[{message:{content:t}}]},d={'🤖 Groq: Community AI':raw,'🔍 Extraer Evento FB/IG':{plataforma:'facebook',tipo:'comentario',mensaje:m},'🔧 Preparar Contexto Community AI':{promptSistema:'Entrega el mismo día, sin cargo por urgencia.',wa_link:WA,mensajeUsuario:m},'📊 Obtener Perfil Empresa':{data:{name:'X',description:'Cajones de madera. Entrega el mismo día.',phones:['+17867880417'],emails:[]}},'⚙️ G54: Bot Config':{system_prompt:''},'📄 Obtener Contenido del Post':{}};
 return new Function('$','$input',c)(n=>({isExecuted:n==='🤖 Groq: Community AI',item:{json:d[n]},first:()=>({json:d[n]})}),{item:{json:raw},first:()=>({json:raw})})[0].json;};
const EN='Do you deliver in Miami?',R='Yes, we deliver in Miami. '+WA;
const casos=[ // nombre, comentario, lo que escribió la IA, texto esperado (null = igual que antes), lead esperado
 ['real del 17-dic','Do you guarantee same-day delivery? I have a deadline Friday',`INTENT: commercial\nRESPUE: Yes, we can deliver the same day to meet your Friday deadline. ${WA}\nLEAD: tibio\nPREGUNTA: Could you share the details?\nSIGUIENTE PASO: whatsapp`,'Yes, we can deliver the same day to meet your Friday deadline. '+WA,'tibio'],
 ['RESPONSE',EN,`INTENT: commercial\nRESPONSE: ${R}\nLEAD: warm`,R,'tibio'],
 ['negrita + hot',EN,`**INTENT:** commercial\n**ANSWER:** ${R}\n**LEAD:** hot`,R,'caliente'],
 ['JSON response',EN,JSON.stringify({intent:'commercial',response:R,lead:'tibio'}),R,'tibio'],
 ['variante con promesa inventada',EN,`RESPUE: We offer free delivery in Miami. ${WA}\nLEAD: tibio`,/will confirm/,'tibio'],
 ['variante con enlace ajeno',EN,`RESPUE: Write us at https://malo.gg/x\nLEAD: tibio`,/^Thanks for reaching out/,'tibio'],
 ['etiquetas correctas',EN,`INTENCIÓN: comercial\nRESPUESTA: ${R}\nLEAD: tibio\nPREGUNTA: Size?\nSIGUIENTE PASO: whatsapp`,null],
 ['correctas en español','¿Entregan en Miami?',`INTENCIÓN: comercial\nRESPUESTA: Sí, entregamos en Miami. ${WA}\nLEAD: caliente\nPREGUNTA: ¿Medidas?`,null],
 ['JSON correcto',EN,JSON.stringify({intencion:'comercial',respuesta:R,lead:'tibio'}),null],
 ['sin etiquetas',EN,R,null],['vacía',EN,'',null],
 ['etiqueta exacta gana a la variante',EN,`MESSAGE: otro texto\nRESPUESTA: ${R}\nLEAD: frío`,null],
 ['100.000 caracteres',EN,'RESPUE'+'*_ '.repeat(33000),null],
];
let mal=0;for(const [n,m,t,e,l] of casos){const a=run(A,m,t),t0=Date.now(),d=run(D,m,t),ms=Date.now()-t0;
 const ok=ms<1000&&(e===null?JSON.stringify(a)===JSON.stringify(d):(e instanceof RegExp?e.test(d.respuestaPublica):d.respuestaPublica===e)&&d.lead===l);
 if(!ok)mal++;console.log((ok?'ok  ':'MAL ')+n+(e===null?' (igual que antes)':' -> '+d.respuestaPublica+' {'+d.lead+'}')+(ok?'':' '+ms+' ms'));}
console.log(casos.length-mal+'/'+casos.length+' bien');process.exit(mal?1:0);
