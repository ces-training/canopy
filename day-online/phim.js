/* Máy dựng phim hoạt hình cho bài hát: vẽ bằng canvas theo đúng giây của bài hát (hàm của t), nên tua, dừng, nhảy đoạn đều khớp.
   Khung phim cao 900, rộng tuỳ màn; gốc x ở giữa. Mỗi bài một tệp trong phim/<mã>.js: PHIM[mã] = {anh, ve(P, t)}. */
window.PHIM = window.PHIM || {};
const PHIMM = (() => {
  const K = '#3B1E14', C = Math.cos, N = Math.sin, PI = Math.PI, H = 900;
  const kep = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), u = (t, a, b) => kep((t - a) / (b - a)), lp = (a, b, x) => a + (b - a) * x;
  const ez = { io: x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, ra: x => 1 - Math.pow(1 - x, 3), vao: x => x * x * x, lui: x => { const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); }, thun: x => x <= 0 ? 0 : x >= 1 ? 1 : Math.pow(2, -9 * x) * N((x * 10 - .75) * 2 * PI / 3) + 1, nay: x => { const n = 7.5625, d = 2.75; return x < 1 / d ? n * x * x : x < 2 / d ? n * (x -= 1.5 / d) * x + .75 : x < 2.5 / d ? n * (x -= 2.25 / d) * x + .9375 : n * (x -= 2.625 / d) * x + .984375; } };
  const ng = i => { const x = N(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  /* mặt các bạn: [mắt trái, mắt phải, miệng, bề rộng miệng, màu da] theo điểm ảnh của hình gốc */
  const MAT = { anna: [134, 137, 209, 135, 173, 178, 50, '#E5A06A'], bong: [135, 164, 213, 164, 175, 204, 52, '#FBCB9C'], leo: [95, 157, 170, 157, 132, 198, 48, '#FBC9A0'], mei: [93, 138, 170, 138, 131, 180, 44, '#FACA9E'], vu: [77, 150, 157, 150, 114, 193, 56, '#F6C493'] };
  function may(cv, A, khung) {
    const g = cv.getContext('2d'), kho = {}, P = { g, K, H, W: 1600, kep, u, lp, ez, ng, C, N, PI, A };
    const lop = (f, ...a) => { g.save(); f(...a); g.restore(); };
    /* hình có biến thể mặt: m 0..1 độ mở miệng (null = giữ miệng gốc), b = nhắm mắt, k = đeo kính râm, o = há hốc */
    P.mat = (k, o) => {
      const im = A[k], f = MAT[k]; if (!f || (o.m == null && !o.nh && !o.kinh && !o.ho)) return im;
      const m = o.m == null ? null : Math.round(kep(o.m) * 5) / 5, id = [k, m, +!!o.nh, +!!o.kinh, +!!o.ho].join(); if (kho[id]) return kho[id];
      const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const q = c.getContext('2d'); q.drawImage(im, 0, 0);
      const [x1, y1, x2, y2, mx, my, w, da] = f; q.lineCap = q.lineJoin = 'round'; q.strokeStyle = K; q.lineWidth = 3.2;
      const e = (x, y, a, b, mau) => { q.beginPath(); q.ellipse(x, y, a, b, 0, 0, 7); q.fillStyle = mau; q.fill(); };
      if (m != null || o.ho) {
        e(mx, my, w * .62, 17, da); const a = o.ho ? 1.25 : m, W = w * (.44 - .12 * a), h = 3 + 15 * a;
        if (a < .12) { q.beginPath(); q.moveTo(mx - w * .42, my - 4); q.quadraticCurveTo(mx, my + 12, mx + w * .42, my - 4); q.stroke(); }
        else { q.save(); q.beginPath(); q.ellipse(mx, my + 1, W, h, 0, 0, 7); q.fillStyle = '#7A2420'; q.fill(); q.clip(); e(mx, my + h * .85, W * .8, h * .55, '#EF7F7A'); if (a < 1.1) { q.fillStyle = '#fff'; q.fillRect(mx - W, my - h, W * 2, h * .42); } q.restore(); q.beginPath(); q.ellipse(mx, my + 1, W, h, 0, 0, 7); q.stroke(); }
      }
      if (o.nh) for (const [x, y] of [[x1, y1], [x2, y2]]) { e(x, y, 21, 18, da); q.beginPath(); q.arc(x, y - 4, 13, .25, PI - .25); q.stroke(); }
      if (o.kinh) { q.fillStyle = '#1D2433'; q.lineWidth = 5; q.beginPath(); q.moveTo(x1 - 34, y1 - 8); q.lineTo(x2 + 34, y2 - 8); q.stroke(); for (const [x, y] of [[x1, y1], [x2, y2]]) { q.beginPath(); q.roundRect(x - 29, y - 18, 58, 40, [8, 8, 20, 20]); q.fill(); q.stroke(); q.save(); q.fillStyle = '#ffffff55'; q.beginPath(); q.moveTo(x - 20, y - 12); q.lineTo(x - 6, y - 12); q.lineTo(x - 16, y + 12); q.lineTo(x - 24, y + 4); q.fill(); q.restore(); } }
      if (o.ho) for (const [x, y] of [[x1, y1], [x2, y2]]) { e(x, y, 21, 20, '#fff'); q.lineWidth = 2.6; q.beginPath(); q.ellipse(x, y, 21, 20, 0, 0, 7); q.stroke(); e(x, y, 7, 7, '#3A1712'); }
      return kho[id] = c;
    };
    /* đặt một nhân vật: (x, y) là chân, h cao; r nghiêng, b uốn cong người, w bước chân (pha), sx sy bóp giãn, f lật, a mờ, ax ay điểm neo */
    P.sp = (k, x, y, h, o = {}) => {
      const im = P.mat(k, o); if (!im || !im.width || h <= 0) return; const w = im.width * h / im.height, ax = o.ax ?? .5, ay = o.ay ?? 1;
      g.save(); g.translate(x, y); if (o.r) g.rotate(o.r); g.scale((o.f ? -1 : 1) * (o.sx ?? 1), o.sy ?? 1); if (o.a != null) g.globalAlpha *= kep(o.a);
      if (!o.b && o.w == null) g.drawImage(im, -w * ax, -h * ay, w, h);
      else {
        const L = o.w == null ? 0 : .2, n = 26, hh = h * (1 - L);
        if (L) for (const s of [0, 1]) { const nh = Math.max(0, N(o.w + s * PI)) * .45, H0 = h * L; g.drawImage(im, im.width * s / 2, im.height * (1 - L) - 2, im.width / 2, im.height * L + 2, -w * ax + w * s / 2, -H0 - 1, w / 2, H0 * (1 - nh) + 1); }
        g.translate(0, -h * L); const d = hh / n; for (let i = 0; i < n; i++) { const sy = im.height * (1 - L) * (1 - (i + 1) / n); g.drawImage(im, 0, sy, im.width, im.height * (1 - L) / n + 1, -w * ax, -d - .4, w, d + 1.2); g.translate(0, -d); g.rotate((o.b || 0) / n); }
      }
      g.restore();
    };
    /* vẽ sẵn các nét mặt lúc rảnh, để tới câu hát đầu tiên máy không bị khựng */
    P.san = () => { const v = []; for (const k in MAT) if (A[k] && A[k].width) for (const nh of [0, 1]) for (let m = 0; m <= 5; m++) v.push([k, { m: m / 5, nh }]); const q = () => { const h = performance.now() + 8; while (v.length && performance.now() < h) P.mat(...v.shift()); if (v.length) setTimeout(q, 30); }; q(); };
    P.bong = (x, y, w, a = .16) => { g.fillStyle = `rgba(40,25,15,${a})`; g.beginPath(); g.ellipse(x, y, w, w * .16, 0, 0, 7); g.fill(); };
    P.o = (x, y, a, b, mau, vien = 5, r = 0) => { g.beginPath(); g.ellipse(x, y, Math.max(0, a), Math.max(0, b), r, 0, 7); if (mau) { g.fillStyle = mau; g.fill(); } if (vien) { g.strokeStyle = K; g.lineWidth = vien; g.stroke(); } };
    P.h = (x, y, w, h, r, mau, vien = 5) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (mau) { g.fillStyle = mau; g.fill(); } if (vien) { g.strokeStyle = K; g.lineWidth = vien; g.stroke(); } };
    P.dg = (ds, mau, vien = 5, kin = true) => { g.beginPath(); ds.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); if (kin) g.closePath(); g.lineJoin = g.lineCap = 'round'; if (mau) { g.fillStyle = mau; g.fill(); } if (vien) { g.strokeStyle = K; g.lineWidth = vien; g.stroke(); } };
    const PH = "'Baloo 2','Noto Sans SC','Noto Sans CJK SC',sans-serif"; P.PH = PH;
    P.chu = (s, x, y, co, mau, o = {}) => { g.save(); g.translate(x, y); if (o.r) g.rotate(o.r); const k = o.s ?? 1; g.scale(k * (o.sx || 1), k); if (o.a != null) g.globalAlpha *= kep(o.a); g.font = `${o.d || 800} ${co}px ${o.ph || PH}`; g.textAlign = o.can || 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; if (/[\u3400-\u9fff]/.test(s)) { g.textBaseline = 'alphabetic'; const q = g.measureText(s); g.translate(0, (q.actualBoundingBoxAscent - q.actualBoundingBoxDescent) / 2); } if (o.vien !== 0) { g.strokeStyle = o.mv || '#fff'; g.lineWidth = o.vien || co * .2; g.strokeText(s, 0, 0); } g.fillStyle = mau; g.fillText(s, 0, 0); g.restore(); };
    /* khói bụp, tia va chạm, pháo giấy */
    P.bup = (x, y, r, t, t0, d = .5, mau = '#fff') => { const k = (t - t0) / d; if (k <= 0 || k >= 1) return; for (let i = 0; i < 11; i++) { const a = i * 2 * PI / 11 + ng(i) * .5, q = r * (.35 + ez.ra(k) * .8), s = r * (.27 + ng(i + 5) * .17) * (1 - ez.ra(k)); if (s > 2) P.o(x + C(a) * q, y + N(a) * q * .75, s, s, mau, 3.5 * (1 - k)); } };
    P.tia = (x, y, r, t, t0, d = .4, mau = '#FFD23F', n = 12) => { const k = (t - t0) / d; if (k <= 0 || k >= 1) return; g.save(); g.strokeStyle = mau; g.lineWidth = 11 * (1 - k); g.lineCap = 'round'; for (let i = 0; i < n; i++) { const a = i * 2 * PI / n + .2, r1 = r * (.5 + ez.ra(k) * .6), r2 = r * (.75 + ez.ra(k) * .75); g.beginPath(); g.moveTo(x + C(a) * r1, y + N(a) * r1); g.lineTo(x + C(a) * r2, y + N(a) * r2); g.stroke(); } g.restore(); };
    P.giay = (t, t0, n = 70, d = 3) => { const e = t - t0; if (e < 0 || e > d) return; const M = ['#F25F5C', '#FFD23F', '#5BC873', '#3AAFE0', '#FF7BB0', '#7C6BF0']; for (let i = 0; i < n; i++) { const s = i % 2 ? 1 : -1, x = s * (P.W / 2 + 10) - s * (ng(i) * P.W * .62) * ez.ra(kep(e / 1.1)), y = 640 - (380 + 330 * ng(i + 9)) * N(kep(e / 1.5, 0, 1) * PI / 2) + 330 * Math.max(0, e - .7) ** 1.5 * (.5 + ng(i + 3)); g.save(); g.translate(x, y); g.rotate(e * (3 + 5 * ng(i))); g.scale(1, C(e * 9 + i)); g.fillStyle = M[i % 6]; g.fillRect(-9, -6, 18, 12); g.restore(); } };
    P.sao = (x, y, r, mau = '#FFD23F', v = 4, q = 0) => { const d = []; for (let i = 0; i < 10; i++) { const a = -PI / 2 + i * PI / 5 + q, R = i % 2 ? r * .48 : r; d.push([x + C(a) * R, y + N(a) * R]); } P.dg(d, mau, v); };
    P.may = (x, y, s, a = 1) => { g.save(); g.globalAlpha *= a; g.fillStyle = '#fff'; for (const [i, j, r] of [[-60, 0, 34], [-20, -22, 46], [35, -10, 40], [75, 6, 28]]) { g.beginPath(); g.arc(x + i * s, y + j * s, r * s, 0, 7); g.fill(); } g.fillRect(x - 70 * s, y, 150 * s, 34 * s); g.restore(); };
    /* mặt trời có mặt: k 0..1 kính râm đang rơi xuống mắt; ho = giật mình */
    P.troi = (x, y, r, t, o = {}) => {
      g.save(); g.translate(x, y); g.rotate(o.r || 0); for (let i = 0; i < 14; i++) { g.save(); g.rotate(i * PI / 7 + t * .5); const d = r * (1.42 + .1 * N(t * 10 + i * 2)); P.dg([[r * 1.06, -r * .13], [d, 0], [r * 1.06, r * .13]], i % 2 ? '#FFB01F' : '#FFD23F', r * .035); g.restore(); }
      P.o(0, 0, r, r, '#FFD23F', r * .06); P.o(-r * .55, r * .22, r * .17, r * .11, '#FF9F6B', 0); P.o(r * .55, r * .22, r * .17, r * .11, '#FF9F6B', 0);
      const L = o.ho ? .2 : .13; for (const s of [-1, 1]) { P.o(s * r * .33, -r * .1, r * L, r * L * 1.25, o.ho ? '#fff' : K, o.ho ? r * .04 : 0); if (o.ho) P.o(s * r * .33, -r * .1, r * .05, r * .05, K, 0); }
      g.beginPath(); if (o.ho) { P.o(0, r * .42, r * .16, r * .2, '#7A2420', r * .045); } else { g.arc(0, r * .12, r * .42, .25, PI - .25); g.closePath(); g.fillStyle = '#7A2420'; g.fill(); g.strokeStyle = K; g.lineWidth = r * .05; g.stroke(); }
      if (o.k != null) { const y0 = lp(-r * 2.6, -r * .12, ez.nay(kep(o.k))); g.save(); g.translate(0, y0); g.rotate((1 - kep(o.k)) * .6); P.dg([[-r * .75, -r * .16], [r * .75, -r * .16]], null, r * .08, false); for (const s of [-1, 1]) { P.h(s * r * .36 - r * .29, -r * .2, r * .58, r * .42, [r * .06, r * .06, r * .2, r * .2], '#1D2433', r * .05); P.dg([[s * r * .36 - r * .18, -r * .12], [s * r * .36 - r * .04, -r * .12], [s * r * .36 - r * .14, r * .12]], '#ffffff66', 0); } g.restore(); }
      g.restore();
    };
    /* nền là tranh vuông: phủ kín, hai bên lật gương nên không thấy mép */
    P.nen = (k, o = {}) => { const im = A[k], h = H * (o.s || 1), w = im.width * h / im.height, x0 = (o.x || 0); for (let i = -3; i <= 3; i++) { const x = x0 + i * w; if (x + w / 2 < -P.W / 2 - 60 || x - w / 2 > P.W / 2 + 60) continue; g.save(); g.translate(x, o.y || 0); if (i & 1) g.scale(-1, 1); g.drawImage(im, -w / 2 - .7, 0, w + 1.4, h); g.restore(); } };
    P.den = (mau) => { g.fillStyle = mau; g.fillRect(-P.W / 2 - 400, -300, P.W + 800, H + 600); };
    P.gra = (ds) => { const q = g.createLinearGradient(0, 0, 0, H); ds.forEach(([p, m]) => q.addColorStop(p, m)); g.fillStyle = q; g.fillRect(-P.W / 2 - 400, -300, P.W + 800, H + 600); };
    P.toa = (m1, m2, x, y, t, n = 16) => { P.den(m1); g.fillStyle = m2; for (let i = 0; i < n; i++) { const a = i * 2 * PI / n + t; g.beginPath(); g.moveTo(x, y); g.arc(x, y, 2200, a, a + PI / n); g.fill(); } };
    P.rung = (t, t0, m = 16, d = .45) => { const k = (t - t0) / d; return k > 0 && k < 1 ? [N(t * 90) * m * (1 - k), C(t * 77) * m * (1 - k)] : [0, 0]; };
    /* chuyển cảnh: vạt màu quét chéo, che kín đúng giây t0 */
    P.quet = (t, t0, maus = ['#FFD23F', '#F25F5C', '#3AAFE0']) => { const k = (t - t0) / .21; if (k < -1 || k > 1) return; const W = P.W / 2 + 420; maus.forEach((m, i) => { const q = k + (i - 1) * .16, x = lp(-2 * W, 2 * W, kep((q + 1) / 2)) + (i - 1) * 60; g.fillStyle = m; g.beginPath(); g.moveTo(x - W, -20); g.lineTo(x + W, -20); g.lineTo(x + W - 260, H + 20); g.lineTo(x - W - 260, H + 20); g.fill(); }); };
    P.tron = (x, y, r, vien = 12, mv = '#fff') => { g.beginPath(); g.rect(-P.W / 2 - 400, -300, P.W + 800, H + 600); g.arc(x, y, Math.max(0, r), 0, 7, true); g.fillStyle = K; g.fill(); if (r > 0) { g.beginPath(); g.arc(x, y, r, 0, 7); g.strokeStyle = mv; g.lineWidth = vien; g.stroke(); } };
    P.lop = lop;
    /* lời hát chạy chữ, có ngôi sao nhảy theo từng tiếng */
    P.loi = (c, t, o) => {
      const zh = c.l === 'zh', co = zh ? 68 : 58, y0 = 760, cao = 132, mau = zh ? '#C9262C' : '#1B5FC1'; g.save(); g.font = `800 ${co}px ${PH}`; const ds = c.s.map(x => g.measureText(x[0].trimEnd()).width), sp = c.s.map(x => x[0].endsWith(' ') ? co * .26 : zh ? 5 : 0), T = ds.reduce((a, b) => a + b, 0) + sp.reduce((a, b) => a + b, 0);
      const w = Math.min(P.W - 24, T + 120), k = Math.min(1, (P.W - 100) / T); g.globalAlpha = .95; P.h(-w / 2, y0, w, cao, 34, '#fff', 0); g.globalAlpha = 1; P.h(-w / 2, y0, w, cao, 34, null, 5); g.strokeStyle = mau; g.lineWidth = 5; g.stroke();
      const py = zh && c.py && o.py !== false, yy = y0 + (py ? 56 : zh ? 76 : 66); g.scale(k, 1); g.textBaseline = 'middle'; g.textAlign = 'left'; let x = -T / 2, sx = null, sy = 0;
      c.s.forEach((q, i) => { const p = u(t, q[1], q[2]), s = q[0].trimEnd(), dang = t >= q[1] && t < q[2]; g.save(); g.translate(x + ds[i] / 2, yy); if (dang) { const z = 1 + .16 * N(p * PI); g.scale(z, z); } g.translate(-ds[i] / 2, 0); g.fillStyle = '#A3ADA8'; g.fillText(s, 0, 0); if (p > 0) { g.beginPath(); g.rect(-4, -60, (ds[i] + 8) * Math.min(1, p * 1.35), 120); g.clip(); g.fillStyle = mau; g.fillText(s, 0, 0); } g.restore();
        if (dang) { const xn = i + 1 < c.s.length ? x + ds[i] + sp[i] + ds[i + 1] / 2 : x + ds[i] / 2; sx = lp(x + ds[i] / 2, xn, ez.io(p)); sy = -N(p * PI) * 46; } x += ds[i] + sp[i]; });
      g.scale(1 / k, 1); if (sx != null) P.sao(sx * k, y0 - 8 + sy, 27, '#FFD23F', 4, t * 3); if (py) P.chu(c.py, 0, y0 + 105, 29, '#8A4A45', { d: 600, vien: 0, ph: "'Be Vietnam Pro','Noto Sans',sans-serif" }); g.restore();
    };
    /* dây cờ bảy ngày ở mép trên, cờ của ngày đang hát thì vẫy */
    P.co = (l, dang, t, mau, xong = -1) => { const E = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], Z = '一二三四五六天', b = Math.min(168, (P.W - 40) / 7); g.strokeStyle = K; g.lineWidth = 5; g.beginPath(); g.moveTo(-P.W / 2, 4); g.quadraticCurveTo(0, 34, P.W / 2, 4); g.stroke(); for (let i = 0; i < 7; i++) { const x = (i - 3) * b, y = 20 - ((i - 3) / 3) ** 2 * 7, on = i === dang, s = on ? 1.28 : 1; g.save(); g.translate(x, y); g.rotate(on ? .13 * N(t * 16) : .03 * N(t * 3 + i)); g.scale(s, s); P.dg([[-b * .42, 0], [b * .42, 0], [b * .36, 58], [0, 78], [-b * .36, 58]], on || i <= xong ? mau[i] : '#FFF8EC', 4); P.chu(l === 'en' ? E[i] : Z[i], 0, 33, l === 'en' ? 34 : 42, on ? '#fff' : K, { vien: on ? 7 : 0, mv: K }); g.restore(); } };
    P.do = () => { const r = khung.getBoundingClientRect ? khung.getBoundingClientRect() : khung; return r; };
    return P;
  }
  const doi = (ds, duong) => { const A = {}; return Promise.all(Object.entries(ds).map(([k, p]) => new Promise(z => { const i = new Image(); i.onload = i.onerror = () => { A[k] = i; z(); }; i.src = duong(p); }))).then(() => A); };
  return { may, doi, H };
})();
