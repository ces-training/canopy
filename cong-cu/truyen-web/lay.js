// Lấy truyện web Canopy, bỏ bản trùng/bản ôn, xếp theo unit: node lay.js ra.json
const fs = require('fs'), path = require('path'); global.window = {};
require('../../canopy-data.js'); const S = window.SD, REPO = path.join(__dirname, '../..');
// bản ngắn hoặc bản ôn đã nằm trong một truyện khác -> chỉ giữ bản đủ nhất
const BO = { 11: 12, 37: 12, 19: 20, 38: 20, 27: 28, 39: 28, 35: 36, 40: 36, 71: 70, 54: 55, 83: 84, 91: 92, 99: 100, 107: 108 };
const ZH = { 12: '今天星期几？', 20: 'Anna的生日', 28: 'Leo的一天', 36: '才艺日', 84: '丑小鸭', 92: '在山上', 100: '猫在哪儿？', 108: '在饭店' };
const CAT = JSON.parse(fs.readFileSync(path.join(__dirname, 'cat-zh.json'), 'utf8'));   // chỗ cắt lời Trung cho khớp từng tranh
const HOA = { 'My week': 'My Week', 'My busy week': 'My Busy Week', 'Our family': 'Our Family', 'How does my family go?': 'How Does My Family Go?', 'Our weekend trip': 'Our Weekend Trip' };
const ten = t => HOA[t] || t.replace(/^Truyện \d: |^Test Story · /, '').replace(/ \(2\)$| – (kết mới|thêm câu)$/, '');
const anh = p => { const g = p.match(/canh\/(tr|tu)\/(.+)$/); const f = g && `cong-cu/tranh-truyen/goc/${g[1]}_${g[2]}`; return path.join(REPO, f && fs.existsSync(path.join(REPO, f)) ? f : p); };
const nguoi = w => (S.who[w] || [''])[0].split(' · ');
const P = /[，。！？、：；…]+/g, PP = /[,.!?:;…，。！？、：；]+/g;
function gop(a, l) { // các câu liền nhau cùng tranh -> một dòng tranh
  const R = []; for (const x of a) { const t = (x[l] || '').trim(); if (!t) continue; const r = R[R.length - 1];
    const q = { w: x.who, t, py: x.py || '' };
    if (r && r.img === x.img) { const c = r.L[r.L.length - 1]; if (c.w === q.w && q.w === 'narr') { c.t += (l === 'en' ? ' ' : '') + t; c.py += ' ' + q.py; } else r.L.push(q); } else R.push({ img: x.img, L: [q] }); } return R; }
function catPy(py, zh, i) { const n = (zh.slice(0, i).match(P) || []).length; let m, k = 0; PP.lastIndex = 0; if (!n) return 0; while ((m = PP.exec(py))) if (++k === n) { let e = m.index + m[0].length; while (/[”"’]/.test(py[e] || '')) e++; return e; } throw 'pinyin lệch: ' + zh; }
const out = []; let loi = 0;
for (const m of S.map) { const U = { key: m.key, name: m.name, topic: m.topic, st: [] };
  for (const [k, d] of m.items) { if (k !== 'day' || BO[d]) continue; const s = S.days[d].steps.find(x => x.type === 'truyen');
    const e = gop(s.scenes || s.scenes_en, 'en'); for (const r of e) for (const q of r.L) q.t = q.t.replace(/Then he phones$/, 'Then he phones Bông:'); let za = (s.scenes || s.scenes_zh).slice(), tz = s.title_zh;
    if (za[0].who === 'narr' && /—\s*$/.test(za[0].zh)) { const x = za.shift(); tz = tz || x.zh.replace(/—\s*$/, ''); }
    let z = gop(za, 'zh');
    if (CAT[d]) { const t = za.map(x => x.zh.trim()).join(''), py = za.map(x => x.py.trim()).join(' '); let a = 0, b = 0; z = [];
      const nz = (t.match(P) || []).length, np = (py.match(PP) || []).length; if (nz !== np) { console.log('ngày', d, 'số dấu câu lệch', nz, np, t, '|', py); loi++; }
      for (const c of [...CAT[d], null]) { const i = c === null ? t.length : t.indexOf(c, a + 1); if (i < 0) { console.log('không thấy', d, c); loi++; break; } const j = c === null ? py.length : catPy(py, t, i); z.push({ L: [{ w: 'narr', t: t.slice(a, i), py: py.slice(b, j).trim() }] }); a = i; b = j; } }
    if (e.length !== z.length) { console.log('ngày', d, 'số tranh Anh/Trung lệch', e.length, z.length); loi++; }
    const f = L => L.map(q => ({ w: q.w === 'narr' ? null : nguoi(q.w), t: q.t, py: q.py }));
    U.st.push({ d, t: ten(s.title), z: ZH[d] || tz.replace(/（.）|\(.\)/g, ''), rows: e.map((r, i) => ({ img: anh(r.img), en: f(r.L), zh: f((z[i] || { L: [] }).L) })) }); }
  if (U.st.length) out.push(U); }
fs.writeFileSync(process.argv[2], JSON.stringify(out)); console.log(out.length, 'quyển', out.reduce((a, u) => a + u.st.length, 0), 'truyện', out.reduce((a, u) => a + u.st.reduce((b, s) => b + s.rows.length, 0), 0), 'tranh; lỗi', loi);
