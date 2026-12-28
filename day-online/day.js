/* Lớp online Canopy · khung điều khiển. Một phím → cho cả buổi, như bấm slide. Dữ liệu nằm trên máy cô (localStorage).
   ?b=3 mở buổi 3 · ?b=3&co=1 cửa sổ “Bảng của cô” (lời gợi ý, giờ, trang sau) chạy song song với màn chia sẻ. */
const IC = (() => { const s = p => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${p}</svg>`; return {
  tat: s('<path d="M4 9v6h4l5 4V5L8 9z" fill="currentColor"/><path d="M16 9.500l5 5M21 9.500l-5 5"/>'), loa: s('<path d="M4 9v6h4l5 4V5L8 9z" fill="currentColor"/><path d="M17 9a4 4 0 0 1 0 6"/>'), anh: s('<rect x="3" y="6" width="18" height="14" rx="3"/><circle cx="12" cy="13" r="4"/><path d="M8 6l1.500-2.500h5L16 6"/>'),
  luoi: s('<rect x="4" y="4" width="7" height="7" rx="1.500"/><rect x="13" y="4" width="7" height="7" rx="1.500"/><rect x="4" y="13" width="7" height="7" rx="1.500"/><rect x="13" y="13" width="7" height="7" rx="1.500"/>'),
  ghi: s('<path d="M5 4h14v12l-5 4H5z"/><path d="M8 9h8M8 13h5"/>'), but: s('<path d="M4 20l1-5L16 4l4 4L9 19z"/>'), bang: s('<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21l4-4 4 4"/>'),
  mat: s('<circle cx="12" cy="12" r="9"/><path d="M8.500 14.500c2 2 5 2 7 0"/><path d="M9 9.500v.01M15 9.500v.01" stroke-width="3"/>'), gio: s('<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>'),
  xx: s('<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M9 9v.01M15 15v.01M15 9v.01M9 15v.01" stroke-width="3"/>'), full: s('<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>'), cua: s('<rect x="3" y="4" width="13" height="10" rx="2"/><rect x="10" y="11" width="11" height="9" rx="2" fill="currentColor" stroke="none"/>') } })();
const doc = (k, d) => { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d } catch (e) { return d } };
const luu = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true } catch (e) { return false } };
const Q = new URLSearchParams(location.search), CO = Q.has('co'), $ = (s, r) => (r || document).querySelector(s), app = $('#app');
/* routine cố định của mọi buổi (chị Duyên, 25/12/2026) */
const PHAN = [['Sing', '唱一唱'], ['Words', '词语'], ['Sentences', '句子'], ['Practice', '练习'], ['Talk', '说一说'], ['Team', '比一比'], ['Read', '读书'], ['Translate', '翻译'], ['Bye', '再见']];
/* không cho trình duyệt tự dịch: dịch là mất chữ Hán, pinyin và tên các con */
document.documentElement.setAttribute('translate', 'no'); document.documentElement.classList.add('notranslate');
let S = null, KENH = null, net = [], anBut = true, dhT = null, dhC = 0, ghi = doc('cday-ghi', false);
try { KENH = new BroadcastChannel('cday'); KENH.onmessage = e => { const m = e.data; if (m.b !== (S && S.b)) return; if (m.dh != null) { if (!CO) demGio(m.dh); return } S = doc('cday3-' + S.b, S); if (m.to != null) amTo = m.to; amDat(); ve(); } } catch (e) { }
const anhCo = () => doc('cday-anh', {}), riengCo = () => doc('cday-rieng-' + S.b, []);
const gui = x => { try { KENH && KENH.postMessage({ b: S.b, ...x }) } catch (e) { } };

/* ---------- trạng thái ---------- */
function moBuoi(b) {
  S = { b, i: 0, k: 0, st: {}, kids: doc('cday-lop', window.MAU || []), log: [], bo: goc(b).filter(s => s.du).map(s => s.id), t0: 0, py: 1, sts: {}, ...doc('cday3-' + b, {}) };
  S.kids = doc('cday-lop', S.kids); if (!CO) S.am = { tat: 0, cham: 0 }; if (S.t0 && Date.now() - S.t0 > 3 * 36e5) { S.t0 = 0; S.i = S.k = 0; S.log = []; S.st = {}; S.sts = {}; }
  ve();
}
const ghiS = () => { luu('cday3-' + S.b, S); gui({}); };
function dat(p) { Object.assign(S, p); S.sts[trang().id] = S.st; ghiS(); ve(); }
/* danh sách trang = bài + trang riêng cô chèn, trừ trang cô bỏ qua */
const goc = b => { const d = {}; return BAI[b].s.map(s => ({ ...s, id: 'g' + s.t + (d[s.t] = (d[s.t] || 0) + 1) })); };
function tatCa() { const a = goc(S.b); riengCo().forEach(r => { const j = a.findIndex(x => x.id === r.sau); a.splice(j < 0 ? a.length : j + 1, 0, { t: 'own', p: j < 0 ? 8 : a[j].p, min: r.min || 3, vai: 'co', how: 'look', h: { en: '', zh: '' }, n: { lam: ['Trang riêng của cô.'] }, ...r }); }); return a; }
const dung = () => tatCa().filter(s => !S.bo.includes(s.id));
const trang = () => { const a = dung(); S.i = Math.max(0, Math.min(S.i, a.length - 1)); return a[S.i]; };
const nhip = s => MAN[s.t].n(s, BAI[S.b]);
function toi(d) {
  amIm(); const a = dung(), s = trang(), r = d > 0 && MAN[s.t].tiep && MAN[s.t].tiep(s, S.st); if (r) return dat({ st: r }); let k = S.k + d;
  if (d > 0 && k < nhip(s)) return dat({ k });
  if (d < 0 && k >= 0) return dat({ k });
  const i = S.i + d; if (i < 0 || i >= a.length) return; di(i, d < 0 ? nhip(a[i]) - 1 : 0);
}
function di(i, k) {
  S.sts[trang().id] = S.st; S.i = i; S.k = k || 0; S.st = S.sts[trang().id] || {}; net = []; anBut = true; dongHoTat(); an('.phu'); amIm(); HATP.dung();
  if (i > 0 && !S.t0) S.t0 = Date.now(); ghiS(); ve();
}
const an = s => document.querySelectorAll(s).forEach(x => x.remove());
const dc = u => { try { history.replaceState(null, '', u) } catch (e) { } };
const bao = t => { an('.bao'); const d = document.createElement('div'); d.className = 'bao'; d.textContent = t; document.body.append(d); setTimeout(() => d.remove(), 2600); };
/* ---------- âm thanh: tắt mở chung, to nhỏ, đọc chậm. Bấm lại loa đang đọc là dừng; bấm tiếp hay sang trang là im ---------- */
let tieng = null, tiengK = '', amTo = doc('cday-to', 1);
const amCho = x => { if (x) { x.volume = amTo; x.muted = !!(S && S.am && S.am.tat); } };
const amDau = () => document.querySelectorAll('.loa').forEach(b => b.classList.toggle('dang', !!tieng && b.dataset.au === tiengK));
function amIm() { if (tieng) { tieng.onended = null; tieng.pause(); tieng = null; } tiengK = ''; amDau(); }
function amDat() { if (CO || !S) return; amCho(tieng); if (tieng) tieng.playbackRate = S.am && S.am.cham ? .72 : 1; amCho(HATP.a); const f = $('.man-v iframe'); if (f) [[S.am.tat ? 'mute' : 'unMute', []], ['setVolume', [Math.round(amTo * 100)]]].forEach(([func, args]) => { try { f.contentWindow.postMessage(JSON.stringify({ event: 'command', func, args }), '*'); } catch (e) { } }); }
function amDoi(p) { S.am = { ...(S.am || {}), ...p }; luu('cday3-' + S.b, S); gui({}); amDat(); CO ? ve() : amVe(); }
function amKeo(v) { amTo = v; luu('cday-to', v); gui({ to: v }); if (v > 0 && S.am && S.am.tat) amDoi({ tat: 0 }); amDat(); }
function amVe() { const e = $('#am'); if (!e) return; const m = S.am || {}; e.innerHTML = `<button data-x="tat" class="${m.tat ? 'on' : ''}" title="Tắt hoặc mở mọi tiếng (M)" aria-label="Tắt hoặc mở mọi tiếng" aria-pressed="${!!m.tat}">${m.tat ? IC.tat : IC.loa}</button><input type="range" id="am-to" min="0" max="1" step=".05" value="${amTo}" aria-label="To nhỏ" title="To nhỏ"><button data-x="cham" class="${m.cham ? 'on' : ''}" title="Đọc chậm từ và câu (S)" aria-label="Đọc chậm" aria-pressed="${!!m.cham}">🐢</button>`; $('#am-to').oninput = ev => amKeo(+ev.target.value); $('#am-to').onchange = ev => ev.target.blur(); }
function doc1(k) {
  if (tieng && tiengK === k) return amIm(); amIm(); if (S.am && S.am.tat) return bao('Đang tắt tiếng. Cô bấm phím M hoặc nút loa ở thanh dưới để mở.');
  const x = tieng = new Audio(duong(AU[k])); tiengK = k; amCho(x); x.preservesPitch = true; x.defaultPlaybackRate = x.playbackRate = S.am && S.am.cham ? .72 : 1; x.onended = amIm; amDau();
  x.play().catch(() => { if (tieng === x) { amIm(); bao('Chưa phát được tiếng, cô bấm lại nhé.'); } });
}

/* ---------- các con ---------- */
const luot = i => S.log.filter(x => x === i).length;
function cong(i, d) { if (d > 0) S.log = [...S.log, i]; else { const j = S.log.lastIndexOf(i); if (j >= 0) S.log = S.log.filter((_, x) => x !== j); } dat({ log: S.log }); }
function xucXac() {
  if (!S.kids.length) return moLop(); const m = Math.min(...S.kids.map((_, i) => luot(i))), a = S.kids.map((_, i) => i).filter(i => luot(i) === m), c = a[Math.floor(Math.random() * a.length)]; let n = 0;
  const q = matchMedia('(prefers-reduced-motion:reduce)').matches ? 1 : 12; const t = setInterval(() => { document.querySelectorAll('.con').forEach((e, i) => e.classList.toggle('goi', n >= q - 1 ? i === c : i === n % S.kids.length)); if (++n >= q) clearInterval(t); }, 90);
}
function hop(t, html, gan) { an('.phu'); const d = document.createElement('div'); d.className = 'phu'; d.innerHTML = `<div class="hop" role="dialog" aria-label="${esc(t)}"><header><h2>${esc(t)}</h2><button class="x" aria-label="Đóng">×</button></header>${html}</div>`; document.body.append(d); d.onclick = e => { if (e.target === d || e.target.closest('.x')) d.remove(); }; gan && gan(d); return d; }
function moLop() { hop('Tên các con trong lớp', `<p>Mỗi tên một dòng, chỉ tên gọi. Tên lưu trên máy cô, dùng cho mọi buổi.</p><textarea id="dsten" rows="8">${esc(S.kids.join('\n'))}</textarea><p><button class="nut chinh" id="luuten">Lưu</button></p>`, d => { $('#luuten', d).onclick = () => { const k = $('#dsten', d).value.split('\n').map(x => x.trim()).filter(Boolean).slice(0, 12); luu('cday-lop', k); d.remove(); dat({ kids: k, log: S.log.filter(i => i < k.length) }); }; $('#dsten', d).focus(); }); }

/* ---------- đồng hồ, bút, bảng, nhìn cô ---------- */
function dongHoTat() { clearInterval(dhT); dhT = null; dhC = 0; const e = $('#dem'); if (e) e.hidden = true; }
function demGio(s) { if (CO) return gui({ dh: s }); if (dhT) return dongHoTat(); dhC = s; const e = $('#dem'); const f = () => { if (!$('#dem')) return; const el = $('#dem'); el.hidden = false; el.textContent = Math.floor(dhC / 60) + ':' + String(dhC % 60).padStart(2, '0'); el.classList.toggle('gan', dhC <= 10); if (dhC-- <= 0) { clearInterval(dhT); dhT = null; chuong(); setTimeout(dongHoTat, 2500); } }; f(); dhT = setInterval(f, 1000); }
function chuong() { if (S.am && S.am.tat) return; try { const c = new (window.AudioContext || window.webkitAudioContext)(); [660, 880, 1320].forEach((f, i) => { const o = c.createOscillator(), g = c.createGain(); o.frequency.value = f; o.connect(g); g.connect(c.destination); g.gain.setValueAtTime(Math.max(.002, .18 * amTo), c.currentTime + i * .18); g.gain.exponentialRampToValueAtTime(.001, c.currentTime + i * .18 + .5); o.start(c.currentTime + i * .18); o.stop(c.currentTime + i * .18 + .5); }); } catch (e) { } }
let mauBut = '#D3222A';
function veNet() { const c = $('#but'); if (!c) return; const g = c.getContext('2d'); g.clearRect(0, 0, 1280, 620); g.lineCap = g.lineJoin = 'round'; net.forEach(n => { g.strokeStyle = n.m; g.lineWidth = 6; g.beginPath(); n.p.forEach((q, i) => i ? g.lineTo(...q) : g.moveTo(...q)); g.stroke(); }); }
function ganBut() { const c = $('#but'); if (!c) return; const v = e => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * 1280 / r.width, (e.clientY - r.top) * 620 / r.height]; }; c.onpointerdown = e => { c.setPointerCapture(e.pointerId); net.push({ m: mauBut, p: [v(e)] }); c.onpointermove = q => { net[net.length - 1].p.push(v(q)); veNet(); }; }; c.onpointerup = () => c.onpointermove = null; veNet(); }
function batBut(bang) { anBut = !anBut; if (!anBut && bang) S.bang = 1; if (anBut) { S.bang = 0; net = []; } ve(); }
function nhinCo() { if ($('.nhin')) return an('.nhin'); const d = document.createElement('div'); d.className = 'nhin'; d.innerHTML = `<div>👀<p class="en">Look at me!</p><p class="zh">看老师！<i class="py">Kàn lǎoshī!</i></p></div>`; d.onclick = () => d.remove(); document.body.append(d); }

/* ---------- vẽ ---------- */
function phut() { const a = dung(); let t = 0; for (let j = 0; j < S.i; j++) t += a[j].min; const s = a[S.i]; return { ke: t, den: t + s.min, tong: a.reduce((x, y) => x + y.min, 0), qua: S.t0 ? (Date.now() - S.t0) / 6e4 : 0 }; }
/* chữ dài hơn khung thì tự thu nhỏ vừa đủ, không để tràn hay đè tiêu đề */
const vua = () => { const nd = $('#hop .nd'); if (!nd || nd.classList.contains('bh')) return;
  for (let v = 0; v < 4; v++) { const R = nd.getBoundingClientRect(), H = $('#hop').getBoundingClientRect(), T = H.width / 1280; let t = 1e9, b = -1e9, l = 1e9, r = -1e9;
    nd.querySelectorAll('*').forEach(e => { if (e.closest('svg, .ghep, .tv-chon, .lat-a, .tv-a')) return; const q = e.getBoundingClientRect(); if (q.width) { t = Math.min(t, q.top); b = Math.max(b, q.bottom); l = Math.min(l, q.left); r = Math.max(r, q.right); } });
    const z = Math.min(1, (R.height + 6 * T) / (b - t), (H.width - 40 * T) / (r - l)); if (z > .995) return; [...nd.children].forEach(c => { c.style.zoom = (+c.style.zoom || 1) * z * .99; }); } };
function ve() {
  if (!S) return trangChu(); if (CO) return veCo();
  const s = trang(), bai = BAI[S.b], a = dung(), h = HOW[s.how], m = MAN[s.t]; document.body.className = 'day' + (S.py ? '' : ' khong-py'); document.documentElement.lang = 'en';
  if (!$('#san')) app.innerHTML = `<header id="tren"></header><main id="san"><div id="hop"></div></main><aside id="ghi"></aside><footer id="duoi"></footer>`;
  const md = Math.min(...S.kids.map((_, i) => luot(i)));
  $('#tren').innerHTML = `<a class="logo" href="#" data-x="nha" aria-label="Danh sách buổi">${im('cp/nhan-vat/thay_nam_mat')}</a><nav>${PHAN.map((p, i) => { const co = a.findIndex(x => x.p === i && x.t !== 'cover'); return `<button data-p="${co}" class="${s.t === 'cover' ? '' : s.p === i ? 'nay' : i < s.p ? 'qua' : ''}" ${co < 0 ? 'disabled' : ''}><b>${p[0]}</b><span>${p[1]}</span></button>`; }).join('')}</nav><span id="dem" hidden></span>`;
  if (dhT || dhC) { const e = $('#dem'); e.hidden = false; e.textContent = Math.floor(dhC / 60) + ':' + String(Math.max(0, dhC) % 60).padStart(2, '0'); }
  const bia = s.t === 'cover' || s.t === 'own';
  /* đang chiếu video thì không vẽ lại khung: bấm tên con, đếm giờ… video không chạy lại từ đầu */
  const khoa = s.t === 'song' && S.st.mo && anBut && !S.bang ? s.id : '', giu = khoa && $('#hop').dataset.khoa === khoa && $('#hop iframe'); $('#hop').dataset.khoa = khoa;
  if (!giu) { $('#hop').innerHTML = `<div class="tieu ${bia ? 'bia' : ''}">${bia ? '<div></div>' : `<div class="t-chu">${EN(s.h.en, 'x2')}${ZH(s.h.zh, 'x1')}</div>`}<div class="cach"><span>${h[0]}</span><div><b>${h[1]}</b><i>${h[2]}</i></div></div></div><section class="nd ${s.t}">${m.ve(s, S.k, S.st, bai)}</section>${S.bang ? '<div class="bang-trang"></div>' : ''}${anBut ? '' : `<canvas id="but" width="1280" height="620"></canvas><div class="mau-but">${['#D3222A', '#1B5FC1', '#14503A', '#F2A900'].map(c => `<button data-m="${c}" style="background:${c}" class="${c === mauBut ? 'on' : ''}" aria-label="Màu bút"></button>`).join('')}<button data-xoa="1" aria-label="Xoá nét">⌫</button></div>`}`;
  m.gan && m.gan($('#hop'), s, S.k, S.st); ganBut(); amDau(); }
  $('#duoi').innerHTML = `<div class="ds">${S.kids.map((k, i) => `<button class="con ${S.log.length && luot(i) === md && md < 5 ? 'it' : ''}" data-c="${i}" title="Bấm khi con vừa nói. Giữ Shift để bớt."><b>${esc(k)}</b><span>${[0, 1, 2, 3, 4].map(j => `<i class="${j < luot(i) ? 'on' : ''}"></i>`).join('')}</span></button>`).join('')}<button class="them-ten" data-x="lop">${S.kids.length ? '✎' : '+ Tên con'}</button></div>
    <div class="cu">${[['xx', 'xx', 'Gọi tên, ưu tiên con ít nói nhất (R)'], ['gio', 'gio', 'Đồng hồ đếm ngược (T)'], ['but', 'but', 'Bút vẽ lên màn (D)'], ['bang', 'bang', 'Bảng trắng (B)'], ['mat', 'mat', 'Nhìn cô, tạm che màn (F)'], ['ghi', 'ghi', 'Gợi ý cho cô (N)'], ['luoi', 'tq', 'Toàn buổi: xem, bỏ, thêm trang (O)'], ['cua', 'cua', 'Mở Bảng của cô ở cửa sổ riêng'], ['full', 'full', 'Toàn màn hình']].map(x => `<button data-x="${x[1]}" title="${x[2]}" aria-label="${x[2]}" class="${x[1] === 'but' && !anBut && !S.bang || x[1] === 'bang' && S.bang || x[1] === 'ghi' && ghi ? 'on' : ''}">${IC[x[0]]}</button>`).join('')}</div>
    <div class="cu am" id="am"></div><div class="di"><button data-x="lui" aria-label="Lùi">‹</button><button data-x="toi" class="chinh" aria-label="Tiếp">›</button></div>`;
  amVe(); $('#ghi').hidden = !ghi; if (ghi) $('#ghi').innerHTML = goiY(s);
  co(); if (!giu) vua();
}
const docCau = s => { const f = MAN[s.t].doc, x = f && f(s, S.k); return x ? `<p class="doc"><b>Cô đọc:</b> ${esc(x)}${PY[x] ? ` <i>(${esc(PY[x])})</i>` : ''}</p>` : ''; };
const goiY = s => `<div><p class="g-t"><b>${s.min}′ · ${s.vai === 'con' ? 'Con làm chủ, cô lùi lại' : 'Cô dẫn'}</b></p>${docCau(s)}<ul>${s.n.lam.map(x => `<li>${esc(x)}</li>`).join('')}</ul>${s.n.cach ? `<p><b>Chọn một cách, hoặc cách của cô:</b></p><ul>${s.n.cach.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}</div><div>${s.n.noi ? `<p class="g-noi"><b>Cô nói:</b> ${s.n.noi.map(esc).join(' · ')}</p>` : ''}${s.n.nhe ? `<p><b>Con chưa nói được:</b> ${esc(s.n.nhe)}</p>` : ''}${s.n.kho ? `<p><b>Con nói tốt rồi:</b> ${esc(s.n.kho)}</p>` : ''}</div>`;
function co() { const e = $('#san'), h = $('#hop'); if (!e || !h) return; const t = Math.min(e.clientWidth / 1280, e.clientHeight / 620); h.style.transform = `translate(-50%,-50%) scale(${t})`; }
addEventListener('resize', co);

/* cửa sổ riêng của cô */
function veCo() {
  const a = dung(), s = trang(), sau = a[S.i + 1], p = phut(), l = Math.round(p.qua - p.ke); document.body.className = 'co';
  app.innerHTML = `<div class="co-l"><header><h1>Buổi ${S.b} · ${esc(s.h.en || 'Trang của cô')}</h1><p>Phút ${Math.floor(p.qua)}/${p.tong}${S.t0 ? (l > 2 ? ` · chậm ${l}′, có thể bỏ bớt lượt` : l < -2 ? ` · còn dư ${-l}′` : ' · đúng nhịp') : ' · bắt đầu tính khi rời trang bìa'}</p></header><section class="co-g">${goiY(s)}</section><p class="co-s">Nhịp ${Math.min(S.k + 1, nhip(s))}/${nhip(s)}${sau ? ` · Trang sau: ${esc(sau.h.en || 'Trang của cô')} (${sau.min}′)` : ''}</p><div class="co-n"><button class="nut" data-x="lui">‹ Lùi</button><button class="nut chinh" data-x="toi">Tiếp ›</button><button class="nut" data-x="gio">Đếm giờ</button><button class="nut ${S.am && S.am.tat ? 'chinh' : ''}" data-x="tat">${S.am && S.am.tat ? 'Mở tiếng' : 'Tắt tiếng'}</button><button class="nut ${S.am && S.am.cham ? 'chinh' : ''}" data-x="cham">Đọc chậm</button></div><div class="ds">${S.kids.map((k, i) => `<button class="con" data-c="${i}"><b>${esc(k)}</b><span>${[0, 1, 2, 3, 4].map(j => `<i class="${j < luot(i) ? 'on' : ''}"></i>`).join('')}</span></button>`).join('')}</div></div>
    <ol class="co-r">${a.map((x, i) => `<li><button data-i="${i}" class="${i === S.i ? 'nay' : ''}"><span>${esc(PHAN[x.p][0])}</span><b>${esc(x.h.en || 'Trang của cô')}</b><i>${x.min}′</i></button></li>`).join('')}</ol>`;
  const n = $('.co-r .nay'); n && n.scrollIntoView({ block: 'nearest' });
}
/* toàn buổi */
function toanBuoi() {
  const a = tatCa(), b = BAI[S.b], d = a.filter(x => !S.bo.includes(x.id)), tong = d.reduce((x, y) => x + y.min, 0), con = d.filter(x => x.vai === 'con').reduce((x, y) => x + y.min, 0);
  hop(`Buổi ${S.b} · ${b.t.en}`, `<p><b>${tong} phút</b>, trong đó <b>${con} phút</b> các con làm chủ với nhau. Trước buổi con học web ngày ${b.web.join('–')}.</p><ul class="dich">${b.dich.map(x => `<li>${esc(x)}</li>`).join('')}</ul>
   <div class="tq">${PHAN.map((p, i) => { const g = a.filter(x => x.p === i); return g.length ? `<section><h3>${p[0]} <small>${g.filter(x => !S.bo.includes(x.id)).reduce((x, y) => x + y.min, 0)}′</small></h3>${g.map(x => `<div class="${S.bo.includes(x.id) ? (x.du ? 'du' : 'bo') : ''} ${x.id === trang().id ? 'nay' : ''}"><button class="ten" data-toi="${x.id}">${HOW[x.how][0]} ${esc(x.h.en || x.chu || 'Trang của cô')}</button><i>${x.min}′</i><button class="tat" data-bo="${x.id}">${x.t === 'own' ? 'Xoá' : S.bo.includes(x.id) ? (x.du ? 'Dự phòng: dùng' : 'Dùng lại') : 'Bỏ qua'}</button></div>`).join('')}</section>` : ''; }).join('')}</div>
   <form id="them"><h3>Thêm trang của cô, ngay sau trang đang mở</h3><label for="r-chu">Chữ trên màn</label><textarea id="r-chu" rows="2"></textarea><label for="r-link">Link bài hát, video (nếu có)</label><input id="r-link" type="url" placeholder="https://"><label for="r-anh">Ảnh từ máy cô</label><input id="r-anh" type="file" accept="image/*"><button class="nut chinh">Thêm trang</button></form>
   <p><button class="nut" id="lamlai">Dạy lại từ đầu (xoá lượt nói của buổi này)</button></p>`, e => {
    e.querySelectorAll('[data-toi]').forEach(x => x.onclick = () => { const i = dung().findIndex(y => y.id === x.dataset.toi); if (i >= 0) di(i); });
    e.querySelectorAll('[data-bo]').forEach(x => x.onclick = () => { const id = x.dataset.bo, cu = trang().id; if (id[0] === 'r') luu('cday-rieng-' + S.b, riengCo().filter(r => r.id !== id)); else S.bo = S.bo.includes(id) ? S.bo.filter(y => y !== id) : [...S.bo, id]; const j = dung().findIndex(y => y.id === cu); if (j >= 0) S.i = j; else { S.k = 0; S.st = {}; } ghiS(); ve(); toanBuoi(); });
    $('#them', e).onsubmit = ev => { ev.preventDefault(); const xong = anh => { const chu = $('#r-chu', e).value.trim(); let link = $('#r-link', e).value.trim(); if (!/^https:\/\//.test(link)) link = ''; if (!chu && !link && !anh) return bao('Cô thêm chữ, ảnh hoặc link nhé.'); if (!luu('cday-rieng-' + S.b, [...riengCo(), { id: 'r' + Date.now(), sau: trang().id, chu, link, anh, min: 3 }])) return bao('Ảnh quá nặng, trình duyệt không lưu được.'); ghiS(); ve(); toanBuoi(); bao('Đã thêm trang.'); }; const f = $('#r-anh', e).files[0]; f ? docAnh(f, xong) : xong(''); };
    $('#lamlai', e).onclick = () => { Object.assign(S, { i: 0, k: 0, st: {}, sts: {}, log: [], t0: 0 }); e.remove(); ghiS(); ve(); };
  });
}
function docAnh(f, xong) { if (!f) return; const u = URL.createObjectURL(f), i = new Image(); i.onload = () => { const t = Math.min(1, 900 / Math.max(i.width, i.height)), c = document.createElement('canvas'); c.width = i.width * t; c.height = i.height * t; c.getContext('2d').drawImage(i, 0, 0, c.width, c.height); URL.revokeObjectURL(u); xong(c.toDataURL('image/jpeg', .8)); }; i.onerror = () => bao('Không mở được ảnh này.'); i.src = u; }
/* danh sách 60 buổi */
function trangChu() {
  document.body.className = 'nha'; let u = ''; app.innerHTML = `<div class="n-dau">${im('cp/nhan-vat/thay_nam_a')}<div><h1>Canopy, lớp online</h1><p>60 buổi, mỗi buổi 60 phút. Cô mở buổi, chia sẻ màn hình lên Zoom, bấm phím → để đi tiếp.</p></div></div><div class="n-ds">${BUOI.map(b => { const x = BAI[b[0]], d = b[2] !== u ? `<h2>${esc(u = b[2])}</h2>` : ''; return d + `<button data-b="${b[0]}" ${x ? '' : 'disabled'}><b>Buổi ${b[0]}</b><span>${x ? esc(x.t.en) : esc(b[3].split('  →  ')[0])}</span></button>`; }).join('')}</div>`;
}
/* ---------- tay cô ---------- */
const LAM = {
  tat: () => amDoi({ tat: S.am && S.am.tat ? 0 : 1 }), cham: () => amDoi({ cham: S.am && S.am.cham ? 0 : 1 }), toi: () => toi(1), lui: () => toi(-1), lop: moLop, xx: xucXac, tq: toanBuoi, mat: nhinCo, but: () => { if (S.bang) S.bang = 0, anBut = true; batBut(); }, bang: () => { if (!S.bang && !anBut) anBut = true; batBut(1); },
  ghi: () => { ghi = !ghi; luu('cday-ghi', ghi); ve(); }, gio: () => demGio(trang().sec || 60), full: () => { const d = document; d.fullscreenElement ? d.exitFullscreen() : d.documentElement.requestFullscreen && d.documentElement.requestFullscreen().catch(() => { }); },
  cua: () => { const w = window.open('?b=' + S.b + '&co=1', 'cday-co', 'width=980,height=720'); if (!w) bao('Trình duyệt chặn cửa sổ mới. Cô cho phép cửa sổ bật lên rồi bấm lại.'); }, nha: () => { S = null; dc(location.pathname); ve(); }
};
document.addEventListener('click', e => {
  const t = e.target.closest('[data-au],[data-x],[data-c],[data-p],[data-i],[data-b],[data-m],[data-xoa]'); if (!t || t.closest('.phu')) return; const d = t.dataset;
  if (d.au) doc1(d.au); else if (d.x) { e.preventDefault(); LAM[d.x](); } else if (d.c) cong(+d.c, e.shiftKey ? -1 : 1); else if (d.p && +d.p >= 0) di(+d.p); else if (d.i) di(+d.i); else if (d.b) { dc('?b=' + d.b); moBuoi(+d.b); } else if (d.m) { mauBut = d.m; ve(); } else if (d.xoa) { net = []; veNet(); }
  if (t.blur) t.blur();
});
document.addEventListener('keydown', e => {
  if (!S || /INPUT|TEXTAREA/.test(e.target.tagName)) return; if ($('.phu')) { if (e.key === 'Escape') an('.phu'); return; } if (e.ctrlKey || e.metaKey || e.altKey) return;
  const m = { ArrowRight: 'toi', PageDown: 'toi', ' ': 'toi', Enter: 'toi', ArrowLeft: 'lui', PageUp: 'lui', r: 'xx', t: 'gio', d: 'but', b: 'bang', f: 'mat', n: 'ghi', o: 'tq', m: 'tat', s: 'cham' }[e.key.length === 1 ? e.key.toLowerCase() : e.key];
  if (m) { e.preventDefault(); an('.nhin'); LAM[m](); } else if (e.key.toLowerCase() === 'p') { if (trang().t === 'story' && trang().mode === 'dub') return dat({ st: { ...S.st, hien: !S.st.hien } }); dat({ py: S.py ? 0 : 1 }); } else if (e.key === 'z' && S.log.length) dat({ log: S.log.slice(0, -1) }); else if (e.key === 'Escape') an('.nhin');
});
if (CO) setInterval(() => S && veCo(), 20000);
const b0 = +Q.get('b') || window.BUOI0; if (BAI[b0]) moBuoi(b0); else ve();
