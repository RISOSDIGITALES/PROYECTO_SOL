// Prueba Marco (WhatsApp) y Community AI con la IA real (Groq), usando el código vivo de n8n, sin enviar ni guardar nada.
// Uso, desde PROYECTO-SOL:  node scripts/probar_agentes_ia_real.js <carpeta-salida> [marco|community|sales]
// Crea un flujo temporal que solo llama a Groq (para usar su credencial) y lo borra al terminar.
// Espera 65 s entre preguntas: Groq gratis limita las unidades por minuto y Marco comparte ese cupo.
const fs=require('fs'),crypto=require('crypto'),OUT=process.argv[2];
const sec=Object.fromEntries(fs.readFileSync(__dirname+'/../../.secrets.local.md','utf8').split(/\r?\n/).filter(l=>/^[A-Z0-9_]+=/.test(l)).map(l=>[l.slice(0,l.indexOf('=')),l.slice(l.indexOf('=')+1).trim()]));
const SOLO=process.argv[3];
const PROPIAS=process.env.PREGUNTAS?process.env.PREGUNTAS.split('|'):null; // otras preguntas, separadas por |
const MARCO=SOLO&&SOLO!=='marco'?[]:PROPIAS||['Si llega tarde, ¿me devuelven el dinero?','¿El envío lleva seguro?','Es una escultura de vidrio, ¿me garantizan que no se va a romper en el viaje?'];
const SALES=SOLO==='sales'?PROPIAS||['Necesito una caja para el viernes, ¿me aseguran que estará lista?','How many days does it take to build a crate?']:[]; // solo si se pide
const COMM=SOLO&&SOLO!=='community'?[]:PROPIAS||['Do you guarantee same-day delivery? I have a deadline Friday','Is pickup or delivery free in Miami?'];
const N='https://n8n.mdarthurdigital.com',G='https://apigrowth.mdarthurdigital.com/api/n8n/companies/1';
const n8n=async(m,p,b)=>{const r=await fetch(N+'/api/v1'+p,{method:m,headers:{'X-N8N-API-KEY':sec.N8N_API_TOKEN,'Content-Type':'application/json'},body:b&&JSON.stringify(b)});if(!r.ok)throw Error(m+' '+p+' '+r.status+' '+(await r.text()).slice(0,300));return r.json();};
const g54=async p=>{const r=await fetch(G+p,{headers:{Authorization:'Bearer '+sec.G54_AGENT_TOKEN,Accept:'application/json'}});if(!r.ok)throw Error(p+' '+r.status);const j=await r.json();return j.data||j;};
const F=Object.getPrototypeOf(async function(){}).constructor,self={helpers:{httpRequest:async()=>{throw Error('sin red')}}};
const ex=async(code,data,input)=>{const $=n=>{if(!(n in data))return{isExecuted:false,first(){throw Error('sin '+n)},get item(){throw Error('sin '+n)}};return{isExecuted:true,item:{json:data[n]},first:()=>({json:data[n]}),all:()=>[{json:data[n]}]}};
 return (await new F('$','$input','$getWorkflowStaticData',code).call(self,$,{item:{json:input},first:()=>({json:input}),all:()=>[{json:input}]},()=>({})))[0].json;};
const espera=s=>new Promise(r=>setTimeout(r,s*1000));
(async()=>{
 const lista=(await n8n('GET','/workflows?limit=250')).data,cod=(id,n)=>lista.find(w=>w.id===id).nodes.find(x=>x.name===n).parameters.jsCode;
 const idDe=re=>{const w=lista.filter(w=>w.active&&re.test(w.name));if(w.length!==1)throw Error('flujo '+re+': '+w.length);return w[0].id;};
 const m1=idDe(/Marco CE.*01/),m2=idDe(/Marco CE.*02/),m3='J8qbKOF7t4GnhRDT',cm='62tIvF0snsrMj0sM';
 const cred=lista.find(w=>w.id===m3).nodes.find(x=>x.name==='🤖 Groq: Conversación IA').credentials;
 const [emp,prods,bc]=await Promise.all([g54(''),g54('/productos-servicios'),g54('/bot-config')]);
 console.log('datos: prompt',(bc.system_prompt||'').length,'faqs',(bc.faqs||'').length,'productos',prods.length);
 const path='temp-'+crypto.randomUUID();
 const wf=await n8n('POST','/workflows',{name:'TEMP — prueba IA real (borrar)',settings:{saveDataSuccessExecution:'none'},nodes:[
  {id:'a',name:'W',type:'n8n-nodes-base.webhook',typeVersion:2,position:[0,0],webhookId:crypto.randomUUID(),parameters:{httpMethod:'POST',path,responseMode:'lastNode',options:{}}},
  {id:'b',name:'Groq',type:'n8n-nodes-base.httpRequest',typeVersion:4.2,position:[220,0],onError:'continueRegularOutput',credentials:cred,parameters:{method:'POST',url:'https://api.groq.com/openai/v1/chat/completions',authentication:'predefinedCredentialType',nodeCredentialType:'groqApi',sendBody:true,specifyBody:'json',jsonBody:'={{ JSON.stringify($json.body) }}',options:{timeout:90000}}}],
  connections:{W:{main:[[{node:'Groq',type:'main',index:0}]]}}});
 const res=[];let uso=0;
 const ia=async b=>{if(uso)await espera(65);for(let i=0;i<2;i++){const r=await fetch(N+'/webhook/'+path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)});const t=await r.text();let j;try{j=JSON.parse(t);}catch(e){j={error:t.slice(0,200)};}if(Array.isArray(j))j=j[0];uso+=j.usage?.total_tokens||1;if(j.choices)return j;console.log('   Groq no contestó:',JSON.stringify(j).slice(0,300));if(!i)await espera(65);}return null;};
 try{
  await n8n('POST','/workflows/'+wf.id+'/activate');await espera(5); // n8n tarda unos segundos en registrar la dirección
  for(const q of MARCO){
   const inp={telefono:'10000000000',texto:q,nombreContacto:'Ana',empresa:emp,productos:prods,waConfig:{Prompt_Sistema:bc.system_prompt,Instrucciones_IA:'',WA_FAQs:bc.faqs}};
   let c=await ex(cod(m2,'🔧 Combinar Datos'),{'🔍 Cache Config':inp,'Recibir Datos':inp,'📋 Buscar Lead':{data:[]}},{data:[]});
   c={...c,leadId:1,datosRecolectados:{...(c.datosRecolectados||{}),nombre_cliente:'Ana',tipo_flujo:'consulta'},historial:'[x] Cliente: Hola, soy Ana\n[x] Bot: ¿En qué puedo ayudarte hoy, Ana?'};
   c=await ex(cod(m1,'🧠 Clasificar y Preparar Contexto'),{},c);
   const raw=await ia({model:'openai/gpt-oss-120b',messages:[{role:'system',content:c.sistemaIA},{role:'user',content:c.usuarioIA}],temperature:0.3,max_tokens:2500,response_format:{type:'json_object'}});
   if(!raw){res.push({q,error:1});continue;}
   const r=await ex(cod(m3,'🔍 Parsear Respuesta IA'),{'Recibir Datos':c},raw);
   let o={};try{o=JSON.parse(raw.choices[0].message.content);}catch(e){}
   const dijo=o.mensaje||o.respuesta||raw.choices[0].message.content;
   res.push({q,dijo,saldria:r.mensaje,traba:r.compromisoQuitado});
   console.log(`\n[MARCO] ${q}\n  IA:      ${dijo}\n  saldría: ${r.mensaje===dijo?'(igual)':r.mensaje}\n  traba:   ${r.compromisoQuitado}`);
  }
  for(const m of COMM){
   const ev={plataforma:'facebook',tipo:'comentario',mensaje:m};
   const d={'🏢 Aplicar Config Empresa':{G54_COMPANY_ID:1,WA_LINK:'https://wa.me/17867880417'},'⚙️ Config Growth54':{},'🔍 Extraer Evento FB/IG':ev,'📊 Obtener Perfil Empresa':{data:emp},'🎯 Obtener Estrategia RRSS':{data:{}},'📄 Obtener Contenido del Post':{},'⚙️ G54: Bot Config':bc};
   const c=await ex(cod(cm,'🔧 Preparar Contexto Community AI'),d,{});
   const raw=await ia({model:'openai/gpt-oss-120b',messages:[{role:'system',content:c.promptSistema},{role:'user',content:c.mensajeUsuario}],temperature:0.7,max_tokens:2000,reasoning_effort:'low'});
   if(!raw){res.push({q:m,error:1});continue;}
   const r=await ex(cod(cm,'🔍 Parsear Respuesta Community AI'),{...d,'🔧 Preparar Contexto Community AI':c,'🤖 Groq: Community AI':raw},raw);
   res.push({q:m,dijo:raw.choices[0].message.content,saldria:r.respuestaPublica,lead:r.lead});
   console.log(`\n[COMMUNITY] ${m}\n  IA:      ${raw.choices[0].message.content.replace(/\n/g,'\n           ')}\n  saldría: ${r.respuestaPublica}\n  lead:    ${JSON.stringify(r.lead)}`);
  }
  for(const m of SALES){
   const sa=n=>cod('otycsrxrMEMuxuwD',n),d={'🔧 Extraer Mensaje WA':{texto:m,telefono:'10000000000',canal:'whatsapp'},'🏢 Obtener Empresa G54':{data:emp},'⚙️ Obtener WA Config G54':{data:bc},'📦 Obtener Productos G54':{data:prods},'📋 Buscar Lead Existente':{data:[]}};
   const c=await ex(sa('🔧 Preparar Contexto IA'),d,{});d['🔧 Preparar Contexto IA']=c;d['🌐 Detectar Idioma']=await ex(sa('🌐 Detectar Idioma'),d,{});
   const jb=lista.find(w=>w.id==='otycsrxrMEMuxuwD').nodes.find(x=>x.name==='🤖 Groq: Conversación IA').parameters.jsonBody.trim().replace(/^=\{\{/,'').replace(/\}\}$/,'');
   const body=JSON.parse(new Function('$','return ('+jb.trim()+')')(n=>({item:{json:d[n]},first:()=>({json:d[n]})})));
   const raw=await ia(body);if(!raw){res.push({q:m,error:1});continue;}
   const r=await ex(sa('🔍 Parsear Respuesta IA'),d,raw);let dijo=raw.choices[0].message.content;try{dijo=JSON.parse(dijo).mensaje;}catch(e){}
   res.push({q:m,dijo,saldria:r.mensaje,quitadas:r.promesasQuitadas});
   console.log(`\n[SALES] ${m}\n  IA:      ${dijo}\n  saldría: ${r.mensaje===dijo?'(igual)':r.mensaje}\n  quitó:   ${JSON.stringify(r.promesasQuitadas)}\n  idioma:  ${(r.datosRecolectados||{}).idioma}`);
  }
 }finally{
  await n8n('POST','/workflows/'+wf.id+'/deactivate').catch(e=>console.log(e.message));
  for(let i=0;i<8;i++){await espera(5);try{await n8n('DELETE','/workflows/'+wf.id);break;}catch(e){if(i===7)throw e;}} // n8n tarda en despublicar
  console.log('\nflujo temporal borrado; flujos ahora:',(await n8n('GET','/workflows?limit=250')).data.length,'| unidades de Groq:',uso);
 }
 if(OUT)fs.writeFileSync(OUT+'/resultado-ia-real.json',JSON.stringify(res,null,1));
})().catch(e=>{console.error('ERROR',e.message);process.exit(1);});
