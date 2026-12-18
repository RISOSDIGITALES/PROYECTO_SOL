// 18-dic (ítem 862): prueba en local del seguimiento de 23 h por idioma, con el código preparado
// (respaldos-locales/*-despues-seguimiento-idioma-2026-12-18.json). No toca n8n.
const fs = require('fs'), path = require('path');
const R = path.join(__dirname, '..', 'respaldos-locales');
const cargar = f => JSON.parse(fs.readFileSync(path.join(R, `${f}-despues-seguimiento-idioma-2026-12-18.json`), 'utf8'));
const nodo = (w, n) => w.nodes.find(x => x.name === n);
const hace = h => new Date(Date.now() - h * 36e5).toISOString();
const conv = (tel, dc) => ({ canal: 'whatsapp', wa_contact_id: tel, updated_at: hace(23.5), contact: { id: tel, phone: '+' + tel, name: 'X', datos_calificacion: dc } });
const convs = [conv('15550000001', { idioma: 'inglés' }), conv('15550000002', { idioma: 'español' }), conv('15550000003', {})];
let fallas = 0; const ver = (ok, txt) => { console.log((ok ? 'OK   ' : 'FALLA') + ' ' + txt); if (!ok) fallas++; };
function correr(code, fuentes) {
  const $ = n => ({ all: () => fuentes[n] || [], first: () => (fuentes[n] || [])[0] || { json: {} } });
  return new Function('$', '$getWorkflowStaticData', code)($, () => ({}));
}
// Sales AI
const s = cargar('sales-ai'), sc = nodo(s, '🔧 Procesar Follow-ups').parameters.jsCode;
for (const [desc, wa, esperado] of [
  ['texto de la empresa en español', { msg_followup_24h: 'Hola 👋 ¿aún necesitas ayuda?' }, ["Hi 👋 Do you still need help? We're here to assist you.", 'Hola 👋 ¿aún necesitas ayuda?', 'Hola 👋 ¿aún necesitas ayuda?']],
  ['empresa con texto en inglés cargado', { msg_followup_24h: 'Hola 👋 ¿aún necesitas ayuda?', msg_followup_24h_en: 'Hey, still there?' }, ['Hey, still there?', 'Hola 👋 ¿aún necesitas ayuda?', 'Hola 👋 ¿aún necesitas ayuda?']],
  ['texto de la empresa ya en inglés', { msg_followup_24h: 'Hi! Need anything else?' }, ['Hi! Need anything else?', 'Hi! Need anything else?', 'Hi! Need anything else?']],
  ['empresa sin texto', {}, ["Hi 👋 Do you still need help? We're here to assist you.", 'Hola 👋 ¿Sigues necesitando ayuda? Aquí estamos para asistirte.', 'Hola 👋 ¿Sigues necesitando ayuda? Aquí estamos para asistirte.']],
]) {
  const out = correr(sc, {
    '⚙️ Config G54 Follow-up': [{ json: { G54_COMPANY_ID: 1 } }], '🔍 Bot-Config por Empresa (Follow-up)': [{ json: {} }],
    '🔑 WA Config por Teléfono (Follow-up)': [{ json: { wa_access_token: 't', ...wa } }], '📋 Obtener WA Config Sesión (Follow-up)': [{ json: { data: { phone_number_id: 'p' } } }],
    '🔐 G54: Login (Follow-up)': [{ json: { access_token: 'a' } }], '📋 Obtener Conversaciones (Follow-up)': [{ json: { data: convs } }], '📋 Obtener CRM Board (Follow-up)': [{ json: {} }] });
  ver(out.length === 3 && out.every((o, i) => o.json.msg_followup_24h === esperado[i]), `Sales, ${desc}: ${out.map(o => o.json.msg_followup_24h).join(' | ')}`);
}
// Sales AI: el idioma se guarda al conversar
const pc = nodo(s, '🔍 Parsear Respuesta IA').parameters.jsCode;
ver(/datosMerged\.idioma = _id/.test(pc) && pc.indexOf('datosMerged.idioma') > pc.indexOf('const datosMerged') && pc.indexOf('datosMerged.idioma') < pc.indexOf('datosRecolectados: datosMerged'), 'Sales guarda el idioma antes de devolver datosRecolectados');
// Marco
const m = cargar('marco'), mc = nodo(m, '🔧 Procesar Follow-ups').parameters.jsCode;
const tg = { canal: 'telegram', id: 9, updated_at: hace(30), contact: { external_id: '777', name: 'T' } };
const mout = correr(mc, { '📋 Obtener Conversaciones (Follow-up)': [{ json: { data: [...convs, { contact: { phone: 'tg_777', datos_calificacion: { idioma: 'inglés' } } }] } }],
  '📋 Obtener CRM Board (Follow-up)': [{ json: {} }], '📋 Obtener Conversaciones Telegram (Follow-up)': [{ json: { data: [tg] } }] });
ver(mout.length === 4, 'Marco: 3 de WhatsApp + 1 de Telegram (' + mout.length + ')');
ver(/^Hi 👋/.test(mout[0].json.msg_en) && mout[1].json.msg_en === null && mout[2].json.msg_en === null, 'Marco WhatsApp: inglés solo para el cliente en inglés');
ver(/^Hi 👋/.test((mout[3] || { json: {} }).json.msg_en), 'Marco Telegram: cliente en inglés');
// Expresión de envío de Marco (la de los 3 nodos)
const expr = nodo(m, '📤 Enviar Follow-up WhatsApp').parameters.jsonBody;
const dentro = expr.match(/body: (\(\$\('🔧 Procesar Follow-ups'\)[\s\S]*?msg_followup_24h\))/)[1];
for (const [desc, proc, cfg, esp] of [
  ['inglés', { msg_en: 'EN' }, { msg_followup_24h: 'ES' }, 'EN'], ['inglés con texto EN en G54', { msg_en: 'EN' }, { msg_followup_24h: 'ES', msg_followup_24h_en: 'G54EN' }, 'G54EN'],
  ['español', { msg_en: null }, { msg_followup_24h: 'ES' }, 'ES']]) {
  const $ = n => ({ item: { json: n === '🔧 Procesar Follow-ups' ? proc : cfg } });
  const r = new Function('$', 'return ' + dentro)($); ver(r === esp, `Marco envío, ${desc}: ${r}`);
}
for (const n of ['📤 Enviar Follow-up Telegram', '🔄 Marcar 23h Enviado']) ver(JSON.stringify(nodo(m, n).parameters).includes("item.json.msg_en ?"), 'Marco: ' + n + ' usa el mismo texto');
console.log(fallas ? `${fallas} FALLAS` : 'todo bien'); process.exit(fallas ? 1 : 0);
