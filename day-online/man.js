/* Các loại trang của buổi dạy online. Mỗi loại: n(s) = số nhịp bấm “tiếp”, ve(s, k, st) = HTML, gan(el, s, k, st) = thao tác.
   Nguyên tắc: màn chỉ là nền; mọi thứ mở dần theo tay cô (phím →). Không tự đọc, không tự chạy. */
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const duong = p => window.DL ? DL[p] || '' : TN + p;
const im = (p, c, alt) => `<img class="${c || ''}" src="${p.startsWith('data:') ? p : duong(p + '.webp')}" alt="${esc(alt || '')}" draggable="false">`;
const loa = (l, t) => window.AU && AU[l + ':' + t] ? `<button class="loa ${l}" data-au="${l}:${esc(t)}" aria-label="Nghe">${IC.loa}</button>` : '';
const EN = (t, c) => t ? `<div class="en ${c || ''}">${loa('en', t)}<span>${esc(t)}</span></div>` : '';
const ZH = (t, c) => t ? `<div class="zh ${c || ''}">${loa('zh', t)}<span>${esc(t)}${PY[t] ? `<i class="py">${esc(PY[t])}</i>` : ''}</span></div>` : '';
const HAI = (o, c) => EN(o.en, c) + ZH(o.zh, c);
const NGAY_E = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], NGAY_Z = ['星期一', '星期二', '星期三', '星期四', '星期五', '星期六', '星期天'];
const THANG_E = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const SO_Z = ['一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二'], THANG_Z = SO_Z.map(x => x + '月');
const GIO_E = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'].map(x => x + " o'clock"), GIO_Z = SO_Z.map((x, i) => (i === 1 ? '两' : x) + '点');
const NHO = [1, 3, 6, 10, 12];
const homNay = () => { const d = new Date(); return { d: (d.getDay() + 6) % 7, m: d.getMonth(), h: (d.getHours() + (d.getMinutes() >= 30 ? 1 : 0) + 11) % 12 } };
const HOW = {
  fingers: ['🖐', 'Show your fingers', '用手指回答'], write: ['✏️', 'Write and show', '写一写'], chat: ['💬', 'Type, then wait', '打字'], say: ['🎤', 'Say it', '大声说'],
  stand: ['🧍', 'Stand up', '站起来'], find: ['🏃', 'Find it', '找一找'], listen: ['👂', 'Listen', '听一听'], look: ['👀', 'Look', '看一看'], talk: ['👥', 'Talk together', '和朋友说一说']
};
function dongHo(h, c, tay) {
  const a = (h % 12) * 30; let v = '';
  for (let i = 0; i < 12; i++) { const r = i * Math.PI / 6; v += `<text x="${100 + 74 * Math.sin(r)}" y="${100 - 74 * Math.cos(r)}">${i || 12}</text>`; }
  return `<svg class="dh ${c || ''}" viewBox="0 0 200 200"><circle cx="100" cy="100" r="95" class="v"/>${v}<g class="kp"><line x1="100" y1="100" x2="100" y2="38"/></g><g class="kg" style="transform:rotate(${a}deg)"${tay ? ' data-tay="1"' : ''}><line x1="100" y1="100" x2="100" y2="58"/><circle cx="100" cy="54" r="11" class="nam"/></g><circle cx="100" cy="100" r="7" class="t"/></svg>`;
}
const chonTen = (x, on) => `<div class="ten-ds">${S.kids.map((k, i) => `<button data-ten="${x}|${i}" class="${on(i) ? 'on' : ''}">${esc(k)}</button>`).join('') || '<em>Bấm “+ Tên con” ở thanh dưới trước.</em>'}</div>`;
/* truyện: mảng [{img,en,zh}] (Unit 1) hoặc {E:[câu Anh],Z:[câu Trung]} vì lời hai tiếng trên web học chia khác nhau */
const chuTruyen = (s, bai) => { if (s.sc) return s.sc; const T = bai.truyen[s.ref]; return Array.isArray(T) ? T : s.mode === 'zh' ? T.Z : T.E; };
const canhCua = (bai, ref, c) => { const T = bai.truyen[ref]; if (Array.isArray(T)) return T[c]; const e = T.E[c[0]], z = T.Z[c[1]]; return { ...(e || z), en: e ? e.en : '', zh: z ? z.zh : '' }; };
/* tranh truyện: tranh vẽ sẵn, hoặc ghép nhân vật (nv) với tranh từ của câu (vat) */
const canh = (x, c) => x.gh ? `<div class="ghep ${c || ''} v${x.gh.vat.length}">${x.gh.vat.length ? `<div class="gh-v">${x.gh.vat.map(p => im(p)).join('')}</div>` : ''}<div class="gh-n">${x.gh.nv.map(p => im(p)).join('')}</div></div>` : im(x.img, c);

/* thẻ từ: từ cô đã ẩn, các bước bấm, hình của từ (tranh · đồng hồ · tờ lịch hôm nay · vài tranh nhỏ) */
const tvAn = () => doc('cday-antu-' + S.b, []);
const tvBuoc = s => { const an = tvAn(), B = []; s.nhom.forEach(g => { const w = g.items.filter(x => !an.includes(x.en)); if (!w.length) return; if (g.on) B.push({ g, w, mo: 0 }); else w.forEach((_, i) => B.push({ g, w, i, mo: 0 }, { g, w, i, mo: 1 })); B.push({ g, w, mo: 1 }); }); return B; };
const tvHinh = x => { if (x.ic) return `<div class="tv-ic">${x.ic}</div>`; if (x.nay) { const d = new Date(), t = homNay(); return `<div class="to-lich"><b>${THANG_E[t.m].slice(0, 3)}</b><strong>${d.getDate()}</strong><i>${NGAY_E[t.d]}</i></div>`; } return x.gio ? dongHo(x.gio === 'nay' ? homNay().h + 1 : x.gio) : x.im3 ? `<div class="im3">${x.im3.map(p => im(p)).join('')}${x.im3.length > 2 ? '<b>?</b>' : ''}</div>` : im(x.img, /tu\/((mon|tues|wednes|thurs|fri|satur|sun)day|week)$/.test(x.img) ? 'rong' : ''); };

const MAN = {
  cover: { n: () => 1, ve: s => `<div class="cover"><div class="c-anh">${im(s.img)}</div><div class="c-chu"><p class="unit">${BAI[S.b].u ? 'Unit ' + BAI[S.b].u : esc(BAI[S.b].nh || '')}</p>${EN(s.h.en, 'x4')}${ZH(s.h.zh, 'x3')}<div class="the-nho">${HAI(s.q, 'x1')}</div><button class="nut-hat" data-hat="1"><span>▶</span>Sing with me!<i>我们一起唱！</i></button></div></div>`, gan(el) { el.querySelector('[data-hat]').onclick = () => di(dung().findIndex(x => x.t === 'bh' || x.t === 'song')); } },

  today: { n: s => s.show.length * 2, ve(s, k) {
    const t = homNay(), i = Math.min(s.show.length - 1, k >> 1), hien = k % 2 || k >= s.show.length * 2, w = s.show[i];
    const Q = { day: ['What day is it today?', '今天星期几？'], month: ['What month is it now?', '现在是几月？'], time: ['What time is it now?', '现在几点？'] }[w];
    let g = '';
    if (w === 'day') g = `<div class="tuan">${NGAY_E.map((d, j) => `<button class="o ${j > 4 ? 'ct' : ''} ${hien && j === t.d ? 'sang' : ''}" data-tu="day|${j}"><b>${d.slice(0, 3)}</b><span>${NGAY_Z[j]}</span></button>`).join('')}</div>`;
    if (w === 'month') g = `<div class="nam">${THANG_E.map((d, j) => `<div class="o ${hien && j === t.m ? 'sang' : ''}"><b>${d.slice(0, 3)}</b><span>${THANG_Z[j]}</span></div>`).join('')}</div>`;
    if (w === 'time') g = dongHo(hien ? t.h + 1 : 0, 'vua' + (hien ? '' : ' an'));
    const A = w === 'day' ? [`It's ${NGAY_E[t.d]} today.`, `今天${NGAY_Z[t.d]}。`] : w === 'month' ? [`It's ${THANG_E[t.m]} now.`, `现在是${THANG_Z[t.m]}。`] : [`It's ${GIO_E[t.h]}.`, `现在${GIO_Z[t.h]}。`];
    return `<div class="cot giua">${g}${Q[0] === s.h.en ? '' : `<div class="doi">${EN(Q[0], 'x2')}${ZH(Q[1], 'x2')}</div>`}<div class="doi tl ${hien ? '' : 'an'}">${EN(A[0], 'x2')}${ZH(A[1], 'x2')}</div></div>`;
  } },

  mood: { n: () => 1, ve: () => `<div class="bon">${[['happy', "I'm happy.", '我很开心！'], ['tired', "I'm tired.", '我很累。'], ['hungry', "I'm hungry.", '我很饿。'], [null, "I'm great!", '我很好！']].map((m, i) => `<div class="the so"><i class="sott">${i + 1}</i>${m[0] ? im('tranh/' + m[0]) : '<div class="emo">😎</div>'}${EN(m[1], 'x1')}${ZH(m[2], 'x1')}</div>`).join('')}</div>` },

  code: { n: s => 1 + s.items.length * 2, ve(s, k) {
    if (!k) return `<div class="luat">${s.rule.map(r => `<div class="the">${`<div class="emo">${r.ic}</div>`}${EN(r.en, 'x2')}${ZH(r.zh, 'x2')}</div>`).join('')}</div>`;
    const i = (k - 1) >> 1, x = s.items[i], mo = (k - 1) % 2;
    const l = x.en ? 'en' : 'zh', t = x[l];
    return `<div class="cot giua">${mo ? `<div class="so-to">${esc(x.n)}</div><div class="doi">${EN(x.en || x.en2, 'x3')}${ZH(x.zh || x.zh2, 'x3')}</div>`
      : `<div class="tai"><span>👂</span>${loa(l, t).replace('loa', 'loa to')}</div><p class="dem">One, two, three!</p>`}<p class="cham-n">${s.items.map((_, j) => `<i class="${j < i || (j === i && mo) ? 'on' : j === i ? 'nay' : ''}"></i>`).join('')}</p></div>`;
  }, doc: (s, k) => k && s.items[(k - 1) >> 1] && (s.items[(k - 1) >> 1].en || s.items[(k - 1) >> 1].zh) },

  game: { n: () => 1, ve: s => `<div class="tro"><div class="tro-ic">${s.ic}</div><ol class="buoc">${s.lines.map(l => `<li><span class="b-ic">${l.ic}</span><div>${HAI(l, 'x2')}</div></li>`).join('')}</ol></div>${s.bank ? `<div class="kho">${s.bank.map(b => `<div>${b.img ? im(b.img) : ""}${EN(b.en, 'x0')}${ZH(b.zh, 'x0')}</div>`).join('')}</div>` : ''}` },

  fill: { n: s => 1 + s.hide.length, ve(s, k, st) {
    const E = s.set === 'day' ? NGAY_E : THANG_E, Z = s.set === 'day' ? NGAY_Z : THANG_Z, mo = st.mo || {};
    return `<div class="quy ${s.set}">${E.map((e, i) => { const h = s.hide.indexOf(i), an = h >= 0 && h >= k && !mo[i]; return `<div class="q-o ${s.set === 'month' && !NHO.includes(i + 1) ? 'mo' : ''}"><b class="en">${esc(e)}</b><button class="zh ${an ? 'an' : ''}" data-mo="${i}">${an ? '?' : `<span>${Z[i].replace(/^(星期)?(.*?)(月)?$/, (m, a, b, c) => (a ? `<s>${a}</s>` : '') + `<u>${b}</u>` + (c ? `<s>${c}</s>` : ''))}<i class="py">${esc(PY[Z[i]] || '')}</i></span>`}</button></div>`; }).join('')}</div>`;
  }, gan(el, s, k, st) { el.querySelectorAll('[data-mo]').forEach(b => b.onclick = () => { const mo = { ...(st.mo || {}) }; mo[b.dataset.mo] = !mo[b.dataset.mo]; dat({ st: { ...st, mo } }); }); } },

  pick: { n: s => s.qs.length * 2, ve(s, k, st) {
    const i = Math.min(s.qs.length - 1, k >> 1), q = s.qs[i], mo = k % 2 || k >= s.qs.length * 2;
    return `<div class="cot giua">${s.board ? `<div class="bang">${s.board.map(b => `<div><b class="en">${esc(b.h)}</b>${im(b.img)}</div>`).join('')}</div>` : ''}<div class="hoi">${HAI(q.q, 'x3')}</div>
      <div class="chon">${q.o.map((o, j) => `<div class="the so ${mo ? (q.a.includes(j) ? 'dung' : 'mo') : ''}"><i class="sott">${j + 1}</i>${o.img ? im(o.img) : ''}${EN(o.en, o.img ? 'x1' : 'x2')}${ZH(o.zh, o.img ? 'x1' : 'x3')}</div>`).join('')}</div></div>`;
  } },

  /* thẻ từ của buổi (đủ theo khung): từ mới đi từng thẻ, tranh trước chữ sau, rồi cả bảng; từ ôn (on:1) chỉ hiện cả bảng, che chữ rồi mở.
     Nút “Chọn từ”: cô ẩn từ không cần, máy nhớ cho lần sau. Bấm vào thẻ trong bảng để phóng to. */
  tv: { n: s => Math.max(1, tvBuoc(s).length), tiep: (s, st) => st.x != null && st.xk === S.k ? { ...st, x: null } : null, ve(s, k, st) {
    const B = tvBuoc(s), b = B[Math.min(k, B.length - 1)], tong = s.nhom.reduce((a, g) => a + g.items.length, 0), con = tong - tvAn().length; let g;
    const to = (x, mo, ch) => `<div class="tv-1"><div class="tv-a">${tvHinh(x)}</div><div class="tv-c">${mo ? '' : '<b class="tv-hoi">?</b>'}<div class="${mo ? '' : 'an'}">${EN(x.en, x.en.length > 12 ? 'x3' : 'x4')}${ZH(x.zh, 'x4')}${x.zh2 ? ZH(x.zh2, 'x2') : ''}${x.vd ? `<div class="tv-vd">${HAI(x.vd, 'x1')}</div>` : ''}</div>${ch}</div></div>`;
    if (!b) g = '<p class="dem">Cô bấm “Chọn từ” để hiện lại từ.</p>';
    else if (st.x != null && st.xk === k && b.w[st.x]) g = to(b.w[st.x], 1, '<button class="nut nho" data-dong="1">‹</button>');
    else if (b.i != null) g = to(b.w[b.i], b.mo, `<p class="cham-n">${b.w.map((_, j) => `<i class="${j < b.i || (j === b.i && b.mo) ? 'on' : j === b.i ? 'nay' : ''}"></i>`).join('')}</p>`);
    else { const n = b.w.length, c = n < 7 ? n : Math.ceil(n / 2); g = `<div class="tv-b"><div class="doi tv-h">${EN(b.g.h.en, 'x1')}${ZH(b.g.h.zh, 'x0')}</div><div class="tv-l" style="grid-template-columns:repeat(${c},${n < 7 ? 'minmax(0,250px)' : '1fr'})">${b.w.map((x, i) => `<div class="the" data-to="${i}"><div class="tv-n">${tvHinh(x)}</div><div class="${b.mo ? '' : 'an'}">${EN(x.en, 'x0')}${ZH(x.zh, 'x0')}</div></div>`).join('')}</div></div>`; }
    return `${g}<button class="nut tv-chon" data-chon="1">Chọn từ · ${con}/${tong}</button>`;
  }, gan(el, s, k, st) {
    el.querySelectorAll('[data-to]').forEach(b => b.onclick = e => { if (!e.target.closest('.loa')) dat({ st: { ...st, x: +b.dataset.to, xk: k } }); });
    const d = el.querySelector('[data-dong]'); if (d) d.onclick = () => dat({ st: { ...st, x: null } });
    el.querySelector('[data-chon]').onclick = () => hop('Chọn từ dạy trong buổi này', `<p>Bỏ dấu ở từ cô không cần. Máy nhớ lựa chọn này cho lần sau.</p>${s.nhom.map((g, a) => `<h3>${esc(g.h.en)} ${esc(g.h.zh)}</h3><div class="tv-ds">${g.items.map(x => `<label><input type="checkbox" data-w="${esc(x.en)}" id="w-${a}-${esc(x.en).replace(/\W/g, '')}" ${tvAn().includes(x.en) ? '' : 'checked'}> ${esc(x.en)} <span class="zh">${esc(x.zh || '')}</span></label>`).join('')}</div>`).join('')}`, h => h.querySelectorAll('[data-w]').forEach(c => c.onchange = () => { const w = c.dataset.w, a = tvAn().filter(y => y !== w); if (!c.checked) a.push(w); luu('cday-antu-' + S.b, a); const m = nhip(trang()); if (S.k >= m) S.k = m - 1; dat({ st: { ...S.st, x: null } }); }));
  } },

  /* hiểu truyện: 5 câu mỗi truyện. Con được nghe, xem lại câu trong truyện nên không phải nhớ; trả lời xong mới hiện tranh */
  hieu: { n: s => s.qs.length * 2, ve(s, k, st, bai) {
    const i = Math.min(s.qs.length - 1, k >> 1), q = s.qs[i], mo = k % 2 || k >= s.qs.length * 2, x = canhCua(bai, s.ref, q.c), xem = mo || st.l === i;
    return `<div class="hieu"><div class="h-t"><div class="hoi trai">${HAI(q.q, 'x3')}</div><div class="h-o">${q.o.map((o, j) => `<div class="the so ${mo ? (q.a === j ? 'dung' : 'mo') : ''}"><i class="sott">${j + 1}</i>${o.img ? im(o.img) : ''}<div>${EN(o.en, 'x2')}${ZH(o.zh, 'x2')}</div></div>`).join('')}</div><p class="cham-n">${s.qs.map((_, j) => `<i class="${j < i || (j === i && mo) ? 'on' : j === i ? 'nay' : ''}"></i>`).join('')}</p></div>
      <div class="h-p">${xem ? `${canh(x)}<div>${EN(x.en, 'x0')}${ZH(x.zh, 'x0')}</div>` : `<button data-xl="1"><span>👀</span>${EN('Look back', 'x2')}${ZH('再看一看', 'x1')}</button>`}</div></div>`;
  }, gan(el, s, k, st) { const b = el.querySelector('[data-xl]'); if (b) b.onclick = () => dat({ st: { ...st, l: k >> 1 } }); } },

  bridge: { n: s => 2 + s.more.length, ve(s, k) {
    const d = (a, l) => a.map(([t, g]) => `<span class="mau ${k > 0 ? 'g' + g : ''}">${esc(t)}${l === 'zh' && PY[t.replace(/。$/, '')] ? `<i class="py">${esc(PY[t.replace(/。$/, '')])}</i>` : l === 'zh' && PY[t] ? `<i class="py">${esc(PY[t])}</i>` : ''}</span>`).join(l === 'en' ? ' ' : '');
    return `<div class="cau"><div class="ben en">${im('nhan-vat/kids_leo_a', 'nv')}<div class="cs">${loa('en', s.full.en)}${d(s.en, 'en')}</div></div><div class="ben zh">${im('nhan-vat/kids_xiaomei_a', 'nv')}<div class="cs">${loa('zh', s.full.zh)}${d(s.zh, 'zh')}</div></div>
      <div class="them">${s.more.map((m, i) => `<div class="doi ${k > i + 1 ? '' : 'an'}">${EN(m.en, 'x2')}${ZH(m.zh, 'x2')}</div>`).join('')}</div></div>`;
  } },

  move: { n: s => 1 + s.items.length * 2, ve(s, k) {
    const i = (k - 1) >> 1, x = k ? s.items[i] : null, mo = k && (k - 1) % 2; let a = x && x.a;
    if (x && s.live) { const t = homNay(); a = (x.a === 'we' ? t.d > 4 : x.a.startsWith('day') ? (+x.a.slice(3) + 6) % 7 === t.d : +x.a.slice(3) === t.m + 1) ? 'r' : 'l'; }
    const b = (o, m) => `<div class="phia ${mo ? (a === m ? 'dung' : 'mo') : ''}"><div class="emo">${o.ic}</div>${EN(o.en, 'x1')}${ZH(o.zh, 'x1')}</div>`;
    return `<div class="vd">${b(s.l, 'l')}<div class="vd-g">${x ? HAI(x, 'x3') : '<div class="emo to">🚦</div><p class="dem">Ready?</p>'}</div>${b(s.r, 'r')}</div>`;
  } },

  story: { n: (s, bai) => chuTruyen(s, bai).length, ve(s, k, st, bai) {
    const A = chuTruyen(s, bai), i = Math.min(k, A.length - 1), x = A[i], an = s.mode === 'dub' && !st.hien;
    const tay = s.mode === 'look' ? `<div class="hoi trai">${HAI(s.q, 'x3')}</div>` : `${x.who ? `<p class="ai">${esc(x.who)}</p>` : ''}${an ? `<div class="long"><span>🎤</span><p class="en">Your voice!</p><button class="nut" data-hien="1">?</button></div>` : (s.mode === 'dub' ? HAI(x, 'x2') : s.mode === 'en' ? EN(x.en, 'x3') : ZH(x.zh, 'x3'))}`;
    return `<div class="truyen">${canh(x, 'tr')}<div class="tr-c">${tay}<p class="cham-n">${A.map((_, j) => `<i class="${j < i ? 'on' : j === i ? 'nay' : ''}"></i>`).join('')}</p></div></div>`;
  }, gan(el, s, k, st) { const b = el.querySelector('[data-hien]'); if (b) b.onclick = () => dat({ st: { ...st, hien: 1 } }); } },

  write: { n: s => 3, ve(s, k) {
    const N = NET[s.ch], m = N.strokes.length, G = c => `<g transform="translate(0,900) scale(1,-1)">${c}</g>`;
    const o = c => `<svg class="ochu" viewBox="0 0 1024 1024"><path class="ke" d="M0 512H1024M512 0V1024M0 0L1024 1024M1024 0L0 1024"/>${G(c)}</svg>`;
    const dong = N.strokes.map((_, i) => o(N.strokes.slice(0, i + 1).map((p, j) => `<path class="${j === i ? 'moi' : 'cu'}" d="${p}"/>`).join(''))).join('');
    return `<div class="viet"><div class="v-to"><span class="emo">${s.pic}</span><svg class="ochu lon" viewBox="0 0 1024 1024"><path class="ke" d="M0 512H1024M512 0V1024"/>${G(N.strokes.map(p => `<path class="mo" d="${p}"/>`).join('') + N.strokes.map((p, i) => `<clipPath id="cl${i}"><path d="${p}"/></clipPath><path class="chay" style="--i:${i}" clip-path="url(#cl${i})" d="M${N.medians[i].map(q => q.join(' ')).join('L')}"/>`).join(''))}</svg></div>
      <div class="v-ph"><div class="v-dong ${k > 0 ? '' : 'an'}">${dong}</div><div class="v-tu ${k > 1 ? '' : 'an'}">${s.words.map(w => `<div class="the">${ZH(w.zh, 'x2')}${EN(w.en, 'x1')}</div>`).join('')}</div><button class="nut nho" data-lai="1">↻ ${esc(s.ch)}</button></div></div>`;
  }, gan(el) { const b = el.querySelector('[data-lai]'); b.onclick = () => { const v = el.querySelector('.lon'); v.replaceWith(v.cloneNode(true)); }; } },

  clock: { n: s => s.items.length * 2, ve(s, k, st) {
    const i = Math.min(s.items.length - 1, k >> 1), mo = k % 2 || k >= s.items.length * 2, h = st.h && st.hk === k ? st.h : s.items[i], hien = mo || st.hk === k && st.xem;
    if (s.body) return `<div class="gio-t">${mo ? dongHo(h, 'lon') : `<div class="nguoi">🧍</div>`}<div>${EN(GIO_E[h - 1], 'x4')}${ZH(GIO_Z[h - 1], 'x4')}</div></div>`;
    return `<div class="gio-t">${dongHo(h, 'lon', 1)}<div><div class="${hien ? '' : 'an'}">${EN("It's " + GIO_E[h - 1] + '.', 'x3')}${ZH('现在' + GIO_Z[h - 1] + '。', 'x3')}</div><button class="nut nho" data-xem="1">?</button></div></div>`;
  }, gan(el, s, k, st) {
    const x = el.querySelector('[data-xem]'); if (x) x.onclick = () => dat({ st: { ...st, h: st.hk === k && st.h || s.items[Math.min(s.items.length - 1, k >> 1)], hk: k, xem: !(st.hk === k && st.xem) } });
    const g = el.querySelector('[data-tay]'); if (!g) return; const v = g.ownerSVGElement;
    v.onpointerdown = e => { e.preventDefault(); v.setPointerCapture(e.pointerId); const f = ev => { const r = v.getBoundingClientRect(), a = Math.atan2(ev.clientX - r.left - r.width / 2, r.top + r.height / 2 - ev.clientY); const h = Math.round(((a * 6 / Math.PI) + 12) % 12) || 12; g.style.transform = `rotate(${h % 12 * 30}deg)`; return h; }; v.onpointermove = f; v.onpointerup = ev => { const h = f(ev); v.onpointermove = v.onpointerup = null; dat({ st: { ...st, h, hk: k, xem: false } }); }; };
  } },

  chart: { n: () => 1, ve(s, k, st) {
    const c = st.c || {}; return `<div class="cot giua"><div class="doi">${EN(s.fr[0].en, 'x2')}${ZH(s.fr[0].zh, 'x2')}</div><div class="nam to">${THANG_E.map((e, j) => `<button class="o ${st.mo === j ? 'sang' : ''}" data-o="${j}"><b>${e.slice(0, 3)}</b><span>${THANG_Z[j]}</span><em>${S.kids.filter((_, i) => c[i] === j).map(esc).join('<br>')}</em></button>`).join('')}</div>${st.mo != null ? chonTen('c', i => c[i] === st.mo) : ''}</div>`;
  }, gan(el, s, k, st) {
    el.querySelectorAll('[data-o]').forEach(b => b.onclick = () => dat({ st: { ...st, mo: st.mo === +b.dataset.o ? null : +b.dataset.o } }));
    el.querySelectorAll('[data-ten]').forEach(b => b.onclick = () => { const i = b.dataset.ten.split('|')[1], c = { ...(st.c || {}) }; if (c[i] === st.mo) delete c[i]; else c[i] = st.mo; dat({ st: { ...st, c, mo: null } }); });
  } },

  stage: { n: () => 1, ve(s, k, st) { const a = anhCo(); return `<div class="san">${s.sample.map((p, i) => { const r = a[S.b + '-' + i]; return `<div class="the so"><i class="sott">${i + 1}</i>${im(r || p)}<label class="thay" title="Thay bằng ảnh của cô">${IC.anh}<input type="file" accept="image/*" data-anh="${i}" id="anh${i}"></label>${r ? `<button class="bo" data-bo="${i}" title="Bỏ ảnh">×</button>` : ''}</div>`; }).join('')}</div>`; },
    gan(el) {
      el.querySelectorAll('[data-anh]').forEach(f => f.onchange = () => docAnh(f.files[0], d => { const a = anhCo(); a[S.b + '-' + f.dataset.anh] = d; luu('cday-anh', a) ? ve() : bao('Ảnh quá nặng, trình duyệt không lưu được.'); }));
      el.querySelectorAll('[data-bo]').forEach(b => b.onclick = () => { const a = anhCo(); delete a[S.b + '-' + b.dataset.bo]; luu('cday-anh', a); ve(); });
    } },

  talk: { n: () => 1, ve(s, k, st) {
    const l = st.l || {}, x = st.x; return `<div class="truyen">${im(s.img, 'tr')}<div class="tr-c"><div class="the-hoi">${s.cards.map((c, i) => `<button class="${x === i ? 'nay' : ''} ${l[i] ? 'on' : ''}" data-l="${i}">${i + 1}</button>`).join('')}</div>${x != null ? HAI(s.cards[x], 'x3') : `<p class="dem">Choose a number!</p>`}</div></div>`;
  }, gan(el, s, k, st) { el.querySelectorAll('[data-l]').forEach(b => b.onclick = () => dat({ st: { ...st, x: +b.dataset.l, l: { ...(st.l || {}), [b.dataset.l]: 1 } } })); } },

  missing: { n: s => s.order.length * 3, ve(s, k) {
    const r = Math.min(s.order.length - 1, Math.floor(k / 3)), b = k % 3, x = s.order[r];
    return `<div class="luoi">${s.items.map((o, i) => { const mat = i === x && b === 1; return `<div class="the ${i === x && b === 2 ? 'dung' : ''}">${mat ? '<div class="emo trong">?</div>' : im(o.img)}<div class="${b === 1 ? 'an' : b === 2 && i !== x ? 'an' : ''}">${EN(o.en, 'x1')}${ZH(o.zh, 'x1')}</div></div>`; }).join('')}</div>`;
  } },

  /* lật ô đoán tranh: mỗi từ 3 nhịp (hé 2 ô, hé 5 ô, mở hết kèm chữ) */
  lat: { n: s => s.items.length * 3, ve(s, k) {
    const i = Math.min(s.items.length - 1, Math.floor(k / 3)), b = k - i * 3, o = s.items[i], T = [4, 0, 8, 2, 6, 1, 3, 5, 7].map(x => (x * (i % 2 ? 7 : 1) + i) % 9), mo = b >= 2 ? T : T.slice(0, b ? 5 : 2);
    return `<div class="lat"><div class="lat-a">${im(o.img)}<div class="lat-o">${[...Array(9)].map((_, j) => `<i class="${mo.includes(j) ? 'mo' : ''}"></i>`).join('')}</div></div><div class="lat-c">${b >= 2 ? EN(o.en, 'x4') + ZH(o.zh, 'x4') : HAI({ en: 'What is it?', zh: '这是什么？' }, 'x3')}<p class="cham-n">${s.items.map((_, j) => `<i class="${j < i || (j === i && b >= 2) ? 'on' : j === i ? 'nay' : ''}"></i>`).join('')}</p></div></div>`;
  } },

  cast: { n: () => 1, ve(s, k, st, bai) {
    const v = st.v || {}; return `<div class="kich"><div class="vai">${s.roles.map((r, i) => `<button data-v="${i}" class="${st.mo === i ? 'on' : ''}">${im(r.img)}<b>${esc(r.n)}</b><em>${esc(v[i] != null ? S.kids[v[i]] || '' : '')}</em></button>`).join('')}</div>${st.mo != null ? chonTen('v', i => v[st.mo] === i) : ''}<div class="kieu">${s.styles.map((x, i) => `<button data-k="${i}" class="${st.k === i ? 'on' : ''}"><span>${x.ic}</span><em class="en">${esc(x.en)}</em><em class="zh">${esc(x.zh)}</em><i class="py">${esc(PY[x.zh])}</i></button>`).join('')}</div></div>
      ${(L => { const p = x => `<p><b>${esc(x.who || '')}</b>${x.en ? `<span class="en">${esc(x.en)}</span>` : ''}${x.zh ? `<span class="zh">${esc(x.zh)}<i class="py">${esc(PY[x.zh] || '')}</i></span>` : ''}</p>`; return Array.isArray(L) ? `<div class="loi">${L.map(p).join('')}</div>` : `<div class="loi hai-cot"><div>${L.E.map(p).join('')}</div><div>${L.Z.map(p).join('')}</div></div>`; })(bai.truyen[s.ref])}`;
  }, gan(el, s, k, st) {
    el.querySelectorAll('[data-v]').forEach(b => b.onclick = () => dat({ st: { ...st, mo: st.mo === +b.dataset.v ? null : +b.dataset.v } }));
    el.querySelectorAll('[data-k]').forEach(b => b.onclick = () => dat({ st: { ...st, k: +b.dataset.k } }));
    el.querySelectorAll('[data-ten]').forEach(b => b.onclick = () => dat({ st: { ...st, v: { ...(st.v || {}), [st.mo]: +b.dataset.ten.split('|')[1] }, mo: null } }));
  } },

  cando: { n: s => s.items.length, ve: (s, k) => `<ul class="biet">${s.items.map((x, i) => `<li class="${i <= k ? '' : 'an'}">${EN(x.en, 'x2')}${ZH(x.zh, 'x2')}</li>`).join('')}</ul><p class="thang">${['😅', '🙂', '😎'].map((x, i) => `<span><b>${i + 1}</b>${x}</span>`).join('')}</p>` },

  /* hát, xem video: chỉ mở khi cô bấm; giao việc nghe trước */
  song: { n: () => 1, ve(s, k, st) {
    const d = `https://www.youtube.com/watch?v=${s.yt}`;
    return `<div class="hat"><div class="man-v">${st.mo && !window.XEM ? `<iframe src="https://www.youtube-nocookie.com/embed/${s.yt}?rel=0&autoplay=1&playsinline=1&enablejsapi=1${S.am && S.am.tat ? '&mute=1' : ''}" title="${esc(s.ten)}" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe>` : `<${window.XEM ? `a href="${d}" target="_blank" rel="noopener"` : 'button data-phat="1"'} class="phat ${s.l}"><span>▶</span><b class="${s.l}">${esc(s.ten)}</b>${window.XEM ? '<small>Bấm để mở bài hát trên YouTube (bản xem thử không phát trong trang được)</small>' : ''}</${window.XEM ? 'a' : 'button'}>`}<a class="yt" href="${d}" target="_blank" rel="noopener">YouTube ↗</a></div>
      <ol class="buoc">${s.viec.map(l => `<li><span class="b-ic">${l.ic}</span><div>${HAI(l, 'x1')}</div></li>`).join('')}</ol></div>`;
  }, gan(el, s, k, st) { const b = el.querySelector('[data-phat]'); if (b) b.onclick = () => dat({ st: { ...st, mo: 1 } }); } },

  /* bài hát tự dựng: gọi từ Anh – Trung → hát tiếng Anh → hát tiếng Trung, cùng một giai điệu (cong-cu/bai-hat/hat.py) */
  bh: { n: () => 1, ve: s => `<div class="bh${window.PHIM && PHIM[s.ma] ? ' phim' : ''}" data-bh="${s.ma}"><div class="bh-man"></div><div class="bh-nut"><button data-bhx="phat" class="bh-p" aria-label="Phát hoặc dừng">▶</button>${window.PHIM && PHIM[s.ma] ? '<button data-bhx="to" class="bh-to" aria-label="Phóng to phim">⛶</button>' : ''}<button data-bhx="tu">Words 词语</button><button data-bhx="en" class="en">English</button><button data-bhx="zh" class="zh">中文</button><div class="bh-th"><i></i></div><button data-bhx="giong" class="bh-g">🎤 <span></span></button></div></div>`,
    gan(el, s) { HATP.gan(el.querySelector('.bh'), s.ma); } },

  /* mẫu câu: khung có ô trống + thẻ thay; con nói trước, bấm tiếp hiện câu */
  mau: { n: s => s.items.length * 2, ve(s, k) {
    const i = Math.min(s.items.length - 1, k >> 1), x = s.items[i], mo = k % 2 || k >= s.items.length * 2;
    return `<div class="mau-c"><div class="mau-a">${x.gio ? dongHo(x.gio, 'vua') : im(x.img)}<p class="cham-n">${s.items.map((_, j) => `<i class="${j < i ? 'on' : j === i ? 'nay' : ''}"></i>`).join('')}</p></div>
      <div class="mau-p"><div class="mau-h">${HAI(s.ask, 'x2')}</div><div class="mau-d">${mo ? EN(x.en, 'x3') + ZH(x.zh, 'x3') : `<div class="en x3"><span>${esc(s.fr.en).replace('＿', '<u></u>')}</span></div><div class="zh x3"><span>${esc(s.fr.zh).replace('＿', '<u></u>')}</span></div>`}</div></div></div>`;
  } },

  /* xếp từ thành câu: con viết thứ tự số */
  xep: { n: s => s.items.length * 2, ve(s, k) {
    const i = Math.min(s.items.length - 1, k >> 1), x = s.items[i], mo = k % 2 || k >= s.items.length * 2, w = x.w || x.wz, l = x.w ? 'en' : 'zh';
    return `<div class="cot giua"><div class="xep">${w.map((t, j) => `<div class="the so"><i class="sott">${j + 1}</i><div class="${l} x3"><span>${esc(t)}${l === 'zh' && PY[t] ? `<i class="py">${esc(PY[t])}</i>` : ''}</span></div></div>`).join('')}</div><div class="tl ${mo ? '' : 'an'}">${HAI(x, 'x3')}</div></div>`;
  } },

  /* thi đấu hai đội: cô mở ô, cả hai đội cùng làm, cô cộng sao */
  dau: { n: () => 1, tiep: (s, st) => st.x == null ? null : st.h || !s.o[st.x].q ? { ...st, x: null, h: 0, o: { ...(st.o || {}), [st.x]: 1 } } : { ...st, h: 1 }, ve(s, k, st) {
    const p = st.p || [0, 0], o = st.o || {}, doi = st.doi || {}, ben = i => doi[i] != null ? doi[i] : i % 2, D = [['☀️', 'Sun', '太阳队'], ['🌙', 'Moon', '月亮队']], het = s.o.every((_, i) => o[i]);
    const cot = b => `<div class="doi-c d${b}"><div class="d-ten"><span>${D[b][0]}</span><b>${D[b][1]}</b><i>${D[b][2]}</i></div><div class="d-ds">${S.kids.map((t, i) => ben(i) === b ? `<button data-doi="${i}">${esc(t)}</button>` : '').join('')}</div><p class="d-so">${p[b]}</p><div class="d-nut"><button data-tru="${b}" aria-label="Bớt">−</button><button data-cong="${b}" aria-label="Cộng">+${st.x != null ? s.o[st.x].d : 1}</button></div></div>`;
    let g; if (st.x == null) g = `<div class="o9">${s.o.map((x, i) => `<button data-o9="${i}" class="${o[i] ? 'xong' : ''}"><b>${i + 1}</b><span>${x.may ? '?' : '★'.repeat(x.d)}</span></button>`).join('')}</div>`;
    else { const x = s.o[st.x]; if (x.may) g = `<div class="cot giua"><div class="emo to">🍀</div>${HAI({ en: 'Lucky! Everybody gets a star!', zh: '大家都有一颗星！' }, 'x2')}</div>`; else { let a = x.a; if (a.song) { const t = homNay(); a = a.song === 'day' ? { en: `It's ${NGAY_E[t.d]} today.`, zh: `今天${NGAY_Z[t.d]}。` } : a.song === 'month' ? { en: `It's ${THANG_E[t.m]} now.`, zh: `现在是${THANG_Z[t.m]}。` } : { en: `It's ${GIO_E[t.h]}.`, zh: `现在${GIO_Z[t.h]}。` }; }
      g = `<div class="cot giua cau9"><div class="lenh">${HAI(x.l, 'x1')}</div>${x.q.img ? im(x.q.img, 'a9') : `<div class="doi">${HAI(x.q, 'x4')}</div>`}<div class="tl doi ${st.h ? '' : 'an'}">${a.gio ? dongHo(a.gio, 'be') : ''}${HAI(a, 'x3')}</div></div>`; } }
    return `<div class="dau">${cot(0)}<div class="d-g">${g}${het && st.x == null ? '<p class="dem">Well done, both teams!</p>' : ''}</div>${cot(1)}</div>`;
  }, gan(el, s, k, st) {
    const on = (q, f) => el.querySelectorAll(q).forEach(b => b.onclick = () => dat({ st: { ...st, ...f(b.dataset) } })), p = st.p || [0, 0], c = (b, d) => ({ p: p.map((v, i) => i === b ? Math.max(0, v + d) : v) });
    on('[data-o9]', d => { const x = s.o[+d.o9], moi = !(st.o || {})[d.o9]; return { x: +d.o9, h: 0, ...(x.may && moi ? { p: p.map(v => v + 1) } : {}) }; }); on('[data-cong]', d => c(+d.cong, st.x != null ? s.o[st.x].d : 1)); on('[data-tru]', d => c(+d.tru, -1));
    on('[data-doi]', d => { const i = +d.doi, cu = (st.doi || {})[i]; return { doi: { ...(st.doi || {}), [i]: 1 - (cu != null ? cu : i % 2) } }; });
  } },

  /* chuyển ngữ: Leo chỉ hiểu tiếng Anh, Xiaomei chỉ hiểu tiếng Trung, con đứng giữa */
  dich: { n: s => s.items.length * 2, ve(s, k) {
    const i = Math.min(s.items.length - 1, k >> 1), x = s.items[i], mo = k % 2 || k >= s.items.length * 2, E = x.f === 'en';
    const b = (l, nv, noi) => `<div class="d-b ${l} ${noi ? 'noi' : ''}">${im('nhan-vat/kids_' + nv + '_a')}<div class="bong ${noi || mo ? '' : 'cho'}">${noi || mo ? (l === 'en' ? EN(x.en, x.en.length > 34 ? 'x1' : 'x2') : ZH(x.zh, x.zh.length > 13 ? 'x1' : 'x2')) : '<b>?</b>'}</div></div>`;
    return `<div class="dich">${b('en', 'leo', E)}<div class="d-gi">${x.kho ? '<p class="sao">⭐</p>' : ''}<span class="mt">${E ? '➡️' : '⬅️'}</span><p class="dem">You!</p><p class="cham-n">${s.items.map((_, j) => `<i class="${j < i ? 'on' : j === i ? 'nay' : ''}"></i>`).join('')}</p></div>${b('zh', 'xiaomei', !E)}</div>`;
  } },

  exit: { n: () => 1, ve: (s, k, st) => { const r = st.r || {}; return `<div class="cot giua"><div class="doi">${EN(s.fr[0].en, 'x3')}${ZH(s.fr[0].zh, 'x3')}</div><div class="cua">${S.kids.map((t, i) => `<button data-r="${i}" class="${r[i] ? 'on' : ''}"><span>${r[i] ? '👋' : '🚪'}</span>${esc(t)}</button>`).join('')}</div></div>`; },
    gan(el, s, k, st) { el.querySelectorAll('[data-r]').forEach(b => b.onclick = () => { const r = { ...(st.r || {}) }, i = b.dataset.r; r[i] = !r[i]; if (r[i]) S.log = [...S.log, +i]; dat({ st: { ...st, r }, log: S.log }); }); } },

  end: { n: () => 1, ve() { const b = BAI[S.b], n = S.log.length; return `<div class="het"><div>${im('cp/nhan-vat/thay_nam_a', 'thay')}</div><div><p class="tong">${n}</p>${EN(`We spoke ${n} times!`, 'x3')}<div class="zh x3"><span>我们说了${n}次！<i class="py">Wǒmen shuō le ${n} cì!</i></span></div><div class="ngay-w">${b.sau.map(d => `<span>${im('cp/tu/calendar')}<b>Day ${d}</b></span>`).join('')}</div></div></div>`; } },

  own: { n: () => 1, ve: s => `<div class="rieng">${s.anh ? im(s.anh, 'tr') : ''}<div>${s.chu ? `<p class="chu-co">${esc(s.chu).replace(/\n/g, '<br>')}</p>` : ''}${s.link ? `<a class="nut" href="${esc(s.link)}" target="_blank" rel="noopener">▶ Open</a>` : ''}</div></div>` }
};

/* trình phát bài hát: tiếng nằm ngoài trang nên bấm tên con, bút… không làm bài hát ngắt */
const HATP = (() => {
  let a = null, ma = '', o = null, cu = '', giong = 1;
  const H = () => HAT[ma], tep = () => duong('cp/bai-hat/' + ma + (giong ? '' : '-nhac') + '.mp3');
  /* tải trọn tệp trước rồi mới phát: nhảy tới phần Anh, phần Trung luôn đúng chỗ, mạng chập chờn không ngắt giữa bài */
  const KHO = {}; let cho = Promise.resolve();
  function moi(t, xong) { const x = new Audio(), u = tep(); a = x; amCho(x); x.onpause = x.onended = nut; cho = (async () => { if (!KHO[u]) { try { KHO[u] = u.startsWith('data:') ? u : URL.createObjectURL(await (await fetch(u)).blob()); } catch (e) { KHO[u] = u; } } await new Promise(z => { x.onloadedmetadata = z; x.onerror = z; x.src = KHO[u]; }); if (t) x.currentTime = t; xong && xong(); })(); }
  const gio = t => cho.then(() => { a.currentTime = t; });
  const TUAN = NGAY_E.map((e, i) => [e.slice(0, 3), NGAY_Z[i]]);
  /* chữ nào thuộc ngày nào, để ô ngày sáng đúng lúc hát */
  function ngay(c, t) { const i = c.s.findIndex(x => t >= x[1] && t < x[2] + .05); if (i < 0) return -1; const B = c.l === 'en' ? [[0, 0, 1, 1, 2, 2, 3, 3], [4, 4, 5, 5, 5, -1, 6, 6], [], [-1, -1, -1, -1, -1, -1, 0, 0]] : [[0, 0, 0, 1, 2, 3, 4], [5, 5, 5, -1, 6, 6, 6], [], [-1, -1, -1, -1, -1, 0, 0, 0]]; const v = B[c.c][i]; return v == null ? -1 : v; }
  /* bài có phim hoạt hình (phim/<mã>.js): vẽ phim theo giây của bài hát, thay cho màn chữ */
  const PM = {}; let pv = null, cvs = null, kich = '';
  function phim(t) {
    const F = window.PHIM && PHIM[ma]; if (!F) return false; const m = o.querySelector('.bh-man'); let c = m.querySelector('canvas'); if (!c) { m.innerHTML = '<canvas aria-label="Phim hoạt hình của bài hát"></canvas><p class="bh-doi">⏳</p>'; c = m.firstChild; }
    if (!PM[ma]) { PM[ma] = {}; const chu = H().tl.map(x => (x.zh || '') + (x.s ? x.s.map(y => y[0]).join('') : '')).join('') + '用中文唱真棒一二三四五六天', fo = [["800 60px 'Baloo 2'", 'Aa'], ["800 60px 'Noto Sans SC'", chu], ["600 30px 'Be Vietnam Pro'", 'aīíǐìǒǔ']].map(x => document.fonts.load(...x).catch(() => 0)); Promise.all([PHIMM.doi(F.anh, p => duong(p + '.webp')), Promise.race([Promise.all(fo), new Promise(z => setTimeout(z, 4000))])]).then(([A]) => { PM[ma].A = A; cvs = null; if (o && a) canh(a.currentTime); }); }
    if (!PM[ma].A) return true; const r = m.getBoundingClientRect(), k = Math.min(devicePixelRatio || 1, 1920 / r.width), W = Math.max(2, Math.round(r.width * k)), h = Math.max(2, Math.round(r.height * k)); m.querySelector('.bh-doi')?.remove();
    if (c.width !== W || c.height !== h) { c.width = W; c.height = h; } if (cvs !== c) { cvs = c; pv = PHIMM.may(c, PM[ma].A, c); pv.san(); }
    const q = h / 900; pv.W = W / q; pv.g.setTransform(q, 0, 0, q, W / 2, 0); pv.g.save(); try { F.ve(pv, t, H().tl, { py: !document.body.classList.contains('khong-py') }); } catch (e) { console.warn('phim', t, e.message); } for (let i = 0; i < 12; i++) pv.g.restore();
    o.querySelector('.bh-th i').style.width = t / H().dai * 100 + '%'; return true;
  }
  function canh(t) {
    if (phim(t)) return;
    const tl = H().tl; let i = 0; while (i < tl.length - 1 && tl[i + 1].t <= t + .02) i++; const c = tl[i], m = o.querySelector('.bh-man'), k = i + '';
    if (k !== cu) {
      cu = k;
      if (c.k === 'ten' || c.k === 'het') m.innerHTML = `<div class="bh-ten">${im('canh/u1/sc_A7')}<div><p class="en x4">${esc(H().ten.en)}</p><p class="zh x3"><span>${esc(H().ten.zh)}<i class="py">yí ge xīngqī qī tiān</i></span></p>${c.k === 'het' ? '<p class="dem">Well done! 真棒！</p>' : ''}</div></div>`;
      else if (c.k === 'tu') m.innerHTML = `<div class="bh-tu">${im(c.img)}<div><p class="en ${c.en.length > 12 ? 'x3' : 'x4'}" data-d="e"><span>${esc(c.en)}</span></p><p class="zh ${c.en.length > 12 ? 'x3' : 'x4'}" data-d="z"><span>${esc(c.zh)}<i class="py">${esc(PY[c.zh] || '')}</i></span></p></div></div>`;
      else if (c.k === 'dem') m.innerHTML = `<div class="bh-dem ${c.l}">${im('nhan-vat/kids_' + (c.l === 'en' ? 'leo' : 'xiaomei') + '_a')}<p class="${c.l}">${c.l === 'en' ? 'Sing in English!' : '用中文唱！'}</p></div>`;
      else { const sau = tl[i + 1]; m.innerHTML = `<div class="bh-hat ${c.l}"><div class="bh-tuan">${TUAN.map((x, j) => `<span data-n="${j}">${x[c.l === 'en' ? 0 : 1]}</span>`).join('')}</div><div class="bh-loi"><div class="bh-nv">${im('nhan-vat/kids_' + (c.l === 'en' ? 'leo' : 'xiaomei') + '_a')}</div><div><p class="bh-l">${c.s.map((x, j) => `<b data-s="${j}">${esc(x[0])}</b>`).join('')}</p>${c.py ? `<p class="bh-py">${esc(c.py)}</p>` : ''}<p class="bh-sau">${sau && sau.k === 'cau' && sau.c > c.c ? esc(sau.s.map(x => x[0]).join('')) : ''}</p></div></div><p class="bh-luot">${c.luot === 1 ? '👂 Listen 听一听' : '🎤 Sing together! 一起唱！'}</p></div>`; }
    }
    if (c.k === 'tu') { m.querySelector('[data-d=e]').classList.toggle('sang', t < c.z); m.querySelector('[data-d=z]').classList.toggle('sang', t >= c.z); }
    if (c.k === 'cau') { c.s.forEach((x, j) => { const b = m.querySelector(`[data-s="${j}"]`); b.style.setProperty('--p', Math.max(0, Math.min(1, (t - x[1]) / (x[2] - x[1]))) * 100 + '%'); }); const n = ngay(c, t); m.querySelectorAll('[data-n]').forEach(e => e.classList.toggle('sang', +e.dataset.n === n)); }
    o.querySelector('.bh-th i').style.width = t / H().dai * 100 + '%';
  }
  function nut() { if (!o) return; o.querySelector('.bh-p').textContent = a && !a.paused ? '❚❚' : '▶'; o.classList.toggle('chay', !!a && !a.paused); o.querySelector('.bh-g').classList.toggle('tat', !giong); o.querySelector('.bh-g span').textContent = giong ? 'on' : 'off'; }
  /* giây của bài hát trên một số máy nhảy từng nấc: đi theo đồng hồ máy cho hình trôi êm, chỉ kéo nhẹ về đúng tiếng */
  let dh = null; function giay() { const t = a.currentTime, n = performance.now() / 1000; if (a.paused || !dh || dh.a !== a) { dh = { a, t, n }; return t; } let x = dh.t + (n - dh.n); const l = t - x; x = Math.abs(l) > .15 ? t : x + l * .06; dh.t = Math.max(Math.abs(l) > .15 ? 0 : dh.t, x); dh.n = n; return dh.t; }
  function vong() { if (!a) return; if (!document.body.contains(o)) { const m = document.querySelector('.bh'); if (!m) { a.pause(); return; } } canh(giay()); if (!a.paused) requestAnimationFrame(vong); }
  function phat() { cho.then(() => a.play()).then(() => { nut(); vong(); }).catch(() => bao('Chưa phát được bài hát, cô bấm lại nhé.')); }
  function nhay(l) { const tl = H().tl, x = l === 'tu' ? tl.find(y => y.k === 'tu') : tl.find(y => y.k === 'dem' && y.l === l); cu = ''; gio(x.t).then(phat); }
  return { gan(e, m) {
    o = e; cu = ''; if (m !== ma || !a) { if (a) a.pause(); ma = m; giong = 1; moi(0); }
    canh(a.currentTime); nut(); if (o.classList.contains('phim')) new ResizeObserver(() => a && a.paused && canh(a.currentTime)).observe(o.querySelector('.bh-man')); const v = o.querySelector('.bh-th'); v.onclick = ev => { const r = v.getBoundingClientRect(); const t = (ev.clientX - r.left) / r.width * H().dai; gio(t).then(() => canh(t)); };
    o.querySelectorAll('[data-bhx]').forEach(b => b.onclick = () => { const x = b.dataset.bhx; if (x === 'to') { const d = document; d.fullscreenElement ? d.exitFullscreen() : o.requestFullscreen ? o.requestFullscreen().catch(() => bao('Trình duyệt không cho phóng to ở đây.')) : 0; } else if (x === 'phat') a.paused ? (a.ended && (a.currentTime = 0), phat()) : a.pause(); else if (x === 'giong') { const t = a.currentTime, ch = !a.paused; a.pause(); giong = 1 - giong; moi(t, () => ch && phat()); nut(); } else nhay(x); });
  }, dung() { if (a) a.pause(); }, get a() { return a; } };
})();
