// Lập danh mục "câu → tệp giọng" từ canopy-data.js (ngày 1–120): node dump_clips.js out/clips.json
global.window = {};
require('../../canopy-data.js');
const days = window.SD.days;
const cat = { en: {}, zh: {} };
const add = (l, t, a) => { if (!t || !a || !cat[l]) return; (cat[l][t] = cat[l][t] || new Set()).add(a); };
(function walk(o) {
  if (Array.isArray(o)) return o.forEach(walk);
  if (o && typeof o === 'object') {
    if (o.en && o.a_en) add('en', o.en, o.a_en);
    if (o.zh && o.a_zh) add('zh', o.zh, o.a_zh);
    if (o.say && o.say.t && o.say.a) add(o.say.l, o.say.t, o.say.a);
    if (o.t && o.l && o.a) add(o.l, o.t, o.a);
    if (o.q && o.a_q) add('zh', o.q, o.a_q);
    if (typeof o.a === 'string' && o.a_a) add('zh', o.a, o.a_a);
    Object.values(o).forEach(walk);
  }
})(Object.values(days).map(d => d.steps));
const out = { en: {}, zh: {} };
for (const l of ['en', 'zh']) for (const [t, s] of Object.entries(cat[l])) out[l][t] = [...s];
require('fs').writeFileSync(process.argv[2], JSON.stringify(out, null, 1));
console.log('en', Object.keys(out.en).length, 'zh', Object.keys(out.zh).length);
