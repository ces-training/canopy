/* Gom "bộ đồ nghề" của từng buổi từ web 120 ngày: thẻ từ (tranh, chữ), cặp câu Anh–Trung có giọng, truyện hai ngày trước buổi, video hát.
   node cong-cu/day-online/bo_do.js <khung.json gộp> <ra.json>   (khung = canopy-a/b/c.json của kho chương trình) */
const fs = require('fs'), path = require('path'); global.window = {}; require(path.resolve('canopy-data.js')); const D = window.SD;
const K = JSON.parse(fs.readFileSync(process.argv[2])), ra = {}; const goc = p => (p || '').replace(/^tai-nguyen\//, '').replace(/\.webp$/, '');
const ch = t => t.toLowerCase().replace(/[’‘]/g, "'").replace(/[.!?]/g, '').trim();
const THE = {}, ZH = {};
for (const n in D.days) for (const s of D.days[n].steps) if (s.cards) for (const c of s.cards) { const k = ch(c.en || ''); if (!k) continue; const o = THE[k] = THE[k] || { en: c.en, zh: '', img: '' }; if (!o.zh && c.zh) o.zh = c.zh; if (!o.img && c.img) o.img = goc(c.img); if (c.e && !o.e) o.e = c.e; if (c.zh && !ZH[c.zh]) ZH[c.zh] = k; }
const tach = s => { const r = { moi: [], on: [], nghe: [] }; (s || '').split('|').forEach(p => { p = p.trim(); let k = 'moi'; if (/^Ôn/.test(p)) k = 'on'; else if (/^(Nghe hiểu|Đọc hiểu)/.test(p)) k = 'nghe'; p = p.replace(/^[^:：]*[:：]\s*/, m => /^(Ôn|Nghe|Mới|Đọc)/.test(m) ? '' : m); p.split(/,(?![^(]*\))/).forEach(x => { x = x.trim().replace(/\s*\(.*?\)\s*$/, ''); if (x) r[k].push(x); }); }); return r; };
for (const r of K) {
  const b = r.buoi, web = r.web.map(w => w.ngay), o = ra[b] = { b, u: +r.unit || 0, nhan: r.label_buoi, web, cap: [], truyen: [], video: [], the: [] }, thay = new Set();
  for (const n of web) {
    const d = D.days[n]; if (!d) continue; (d.video || []).forEach(v => o.video.push({ l: v.l, ten: v.t, yt: (v.url.match(/(?:v=|youtu\.be\/|shorts\/|embed\/)([\w-]{11})/) || [])[1] || '' }));
    for (const s of d.steps) {
      if (s.type === 'cn' || s.type === 'pdn') (s.items || [s]).forEach(x => { if (x.en && x.zh && !thay.has(x.en)) { thay.add(x.en); o.cap.push([x.en, x.zh]); } });
      if (s.type === 'truyen') { const L = (a, l) => (a || []).filter(x => x[l]).map(x => ({ img: goc(x.img), who: x.who, [l]: x[l] })); const gop = s.scenes || []; o.truyen.push({ ngay: n, en: s.title, zh: s.title_zh || '', E: L(s.scenes_en || gop, 'en'), Z: L(s.scenes_zh || gop, 'zh') }); }
      if (s.cards) s.cards.forEach(c => o.the.push([c.en, c.zh || '', goc(c.img)]));
    }
  }
  const e = tach(r.lop.en.flash), z = tach(r.lop.zh.flash); const zt = x => (x.match(/^[^a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+(?=\s|$)/i) || [x.split(' ')[0]])[0].trim();
  o.flash = {}; for (const k of ['moi', 'on', 'nghe']) { const zs = z[k].map(zt); o.flash[k] = e[k].map(w => { const c = THE[ch(w)] || {}; return { en: w, zh: c.zh || '', img: c.img || '', e: c.e }; }); const co = new Set(o.flash[k].map(x => x.zh)); o.flash[k + 'Z'] = zs.filter(x => !co.has(x)); }
  o.lop = { slideE: r.lop.en.slide, slideZ: r.lop.zh.slide, truyenE: r.lop.en.truyen, truyenZ: r.lop.zh.truyen, hat: r.lop.en.baihat };
}
fs.writeFileSync(process.argv[3], JSON.stringify({ B: ra, THE }));
