// Курстар тізімі барлық жерде бірдей; материалдар бүтін; ЖИ көмекшінің рұқсаты мен нұсқауы.
const test = require('node:test'), assert = require('node:assert'), fs = require('fs'), path = require('path');
process.env.GEMINI_API_KEY = 'test'; process.env.SUPABASE_URL = 'http://db.test'; process.env.SUPABASE_KEY = 'k';
const R = path.join(__dirname, '..'), rd = (f) => fs.readFileSync(path.join(R, f), 'utf8'), js = (f) => JSON.parse(rd(f));
const { COURSES } = require('../api/_courses.js'), handler = require('../api/ai.js');

test('курстар: сервер, сайт, дерекқор мен бот бірдей', () => {
  const ids = Object.keys(COURSES), pick = (t, re) => [...t.matchAll(re)].map((m) => m[1]);
  const web = [...rd('web/src/app/lib/config.ts').matchAll(/course\('(\w+)', (\d+), \d+\)/g)].map((m) => `${m[1]}-${m[2]}`);
  const sql = rd('supabase/migrations/' + fs.readdirSync(R + '/supabase/migrations').sort()[0]);
  assert.deepEqual(web, ids);
  assert.deepEqual(pick(sql.split('insert into public.courses')[1].split(';')[0], /\('([\w-]+)',/g), ids);
  assert.deepEqual(pick(rd('supabase/functions/telegram/index.ts').split('const COURSES')[1].split(';')[0], /'([\w-]+)':/g), ids);
  for (const v of new Set(js('public/lessons.json').map((l) => l.v))) assert.ok(COURSES[v], v);
});
test('дайын деген әр материалдың файлы, беттері бар; БЖБ жауабы ашық тұрған жоқ', () => {
  const man = js('materials/manifest.json'), prev = js('materials/previews.json'), plans = js('materials/plans.json'), paths = js('materials/paths.json');
  let n = 0;
  for (const l of js('public/lessons.json')) for (const k of ['kmzh', 'pres', 'ws', 'sa']) {
    const key = `${l.v}:${l.n}`, f = man[key] && man[key][k];
    assert.equal(!!f, !!l[k], `${key} ${k}`);
    if (!f) continue; n++;
    assert.ok(fs.statSync(R + '/materials/' + f.path).size > 1000);
    assert.ok(prev[`${key}:${k}`].files.every((x) => fs.existsSync(R + '/public/pv/' + x)), key + k);
    if (k === 'pres') { const d = js(`materials/decks/${l.v}-${l.n}.json`); assert.ok(d.slides.length && d.quiz.every((q) => q[1].includes(q[2]))); for (const s of d.slides) if (s.art) assert.ok(fs.existsSync(`${R}/public/art/${s.art}.webp`), s.art); assert.ok(plans[key].length && paths[key].length); }
  }
  assert.ok(n > 0);
  for (const d of fs.readdirSync(R + '/public/samples')) if (!d.endsWith('.json')) assert.ok(!fs.readdirSync(`${R}/public/samples/${d}`).some((f) => f.startsWith('sa')), d);
});
async function ask(body, { subs = [], free = [] } = {}) {
  let system = null;
  global.fetch = async (url, init = {}) => {
    const u = String(url), json = (b) => ({ ok: true, json: async () => b });
    if (u.includes('/auth/v1/user')) return json({ id: 'u1' });
    if (u.includes('/subscriptions')) return json(subs.map((course) => ({ course })));
    if (u.includes('/free_periods')) return json(free.map((courses) => ({ courses })));
    if (u.includes('/ai_usage')) return json([]);
    system = JSON.parse(init.body).systemInstruction.parts[0].text;
    return new Response('data: {"candidates":[{"content":{"parts":[{"text":"жауап"}]}}]}\n\n');
  };
  const res = { statusCode: 0, body: '', setHeader() {}, write(t) { this.body += t; }, end(t) { if (t) this.body += t; } };
  await handler({ method: 'POST', headers: { authorization: 'Bearer t' }, body }, res);
  return { code: res.statusCode, text: res.body, system };
}
test('ЖИ: жазылымсыз жабық, ашық курстың ғана жоспары кетеді', async () => {
  const q = { q: 'Үш тапсырма құрастыр', v: 'til-5', n: 2, topic: 'Тіл – қарым-қатынас құралы' };
  assert.equal((await ask(q)).code, 402);
  const a = await ask(q, { subs: ['til-5'] }), b = await ask(q, { subs: ['adebiet-5'] });
  assert.equal(a.code, 200); assert.equal(a.text, 'жауап');
  assert.ok(a.system.length > b.system.length + 200); assert.match(a.system, /never invent/);
});
