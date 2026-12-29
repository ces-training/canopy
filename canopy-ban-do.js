/* =====================================================================
   CANOPY · LỘ TRÌNH TRÊN BẢN ĐỒ (chị Duyên nhắc 29/12/2026) – theo đúng bản đồ web 21 ngày (xem-truoc/index.html).
   QUY TẮC LỘ TRÌNH (mọi web học của con phải có đủ):
   1. Mở Bản đồ là thấy ngay con đường của unit đang học, bé (avatar) đứng ở ngày đang học.
   2. Đường đã đi tô vàng, ngày xong hiện ★, ngày đang học nhấp nháy, ngày sau còn khoá.
   3. Luôn có nút "Học ngay!" ghi rõ unit, ngày, tên bài.
   4. Học xong một ngày: nút chính là "Đi tới ngày sau"; bản đồ hiện bé ĐI trên đường sang ngày kế, ngày đó mở khoá.
   5. Xong ngày cuối unit: bé đi tới cờ cuối đường, nút "Học ngay!" dẫn sang unit kế.
   Nạp sau seedling-bai-moi.js. Bản đồ cả khoá: #/ban-do/ca-khoa.
   ===================================================================== */
(function () {
  /* toạ độ dò theo dải đất trống trong tranh the_gioi_canopy.webp (bản đồ 21 ngày); bản trước dùng nhầm toạ độ của tranh Little Seed */
  const POLY = [[36.7,98.96],[38.22,98.01],[39.62,96.6],[40.91,94.89],[42.1,92.94],[43.27,90.98],[44.49,89.1],[45.78,87.4],[47.18,85.98],[48.63,84.72],[50.01,83.23],[51.25,81.4],[52.3,79.24],[53.0,76.67],[53.25,73.85],[53.05,71.01],[52.43,68.38],[51.46,66.09],[50.31,64.09],[49.04,62.34],[47.67,60.82],[46.24,59.5],[44.78,58.28],[43.3,57.12],[41.82,56.01],[40.31,54.99],[38.8,53.97],[37.33,52.81],[35.91,51.44],[34.62,49.73],[33.52,47.64],[32.74,45.14],[32.4,42.35],[32.56,39.51],[33.15,36.85],[34.01,34.43],[35.09,32.3],[36.32,30.47],[37.67,28.88],[39.09,27.53],[40.53,26.25],[42.04,25.24],[43.55,24.25],[45.1,23.45],[46.67,22.8],[48.27,22.39],[49.87,22.03],[51.47,21.78],[53.08,21.74],[54.7,21.62],[56.3,21.46],[57.92,21.51],[59.52,21.81],[61.13,22.04],[62.73,22.36],[64.31,22.89],[65.89,23.51],[67.46,24.17],[69.02,24.88],[70.58,25.59],[72.16,26.21],[73.74,26.71],[75.35,26.89],[76.96,26.99],[78.58,27.07],[80.19,27.11],[81.8,27.09],[83.41,27.02],[85.02,26.84],[86.63,26.59]];
  const END = [86.63, 26.59], XY = ([x, y]) => [x * 1.6, y * .9];
  const LEN = [0]; for (let i = 1; i < POLY.length; i++) { const a = XY(POLY[i - 1]), b = XY(POLY[i]); LEN.push(LEN[i - 1] + Math.hypot(b[0] - a[0], b[1] - a[1])); }
  const at = f => { const s = LEN[LEN.length - 1] * Math.max(0, Math.min(1, f)); let i = 1; while (i < LEN.length - 1 && LEN[i] < s) i++; const t = (s - LEN[i - 1]) / (LEN[i] - LEN[i - 1] || 1), a = POLY[i - 1], b = POLY[i]; return { i, p: [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])] }; };
  const line = P2 => P2.map((p, k) => (k ? 'L' : 'M') + XY(p).map(v => v.toFixed(2)).join(' ')).join(' ');
  const toi = f => { const e = at(f); return line(POLY.slice(0, e.i).concat([e.p])); };
  const viTri = k => Array.from({ length: k }, (_, j) => k === 1 ? .5 : .12 + .76 * j / (k - 1));
  const tenNgay = n => { const d = SD.days[n]; return d.ten || String(d.story || '').replace(/^Truyện \d+: /, '') || d.t; };
  let VUA = 0;   // ngày con vừa học xong, bản đồ chiếu bé đi tiếp từ đây

  /* "Ngày k/8" tính theo thứ tự trên đường (dữ liệu Unit 5–8 ghi lệch: 5,6,7,8,1,2,3,4) */
  SD.map.forEach(B => { const ds = B.items.filter(x => x[0] === 'day').map(x => x[1]); ds.forEach((n, i) => { const d = SD.days[n]; if (d && /^Ngày \d+\/\d+$/.test(d.part)) d.part = `Ngày ${i + 1}/${ds.length}`; }); });

  const caKhoa = viewWorld;
  viewWorld = () => viewMap();
  viewMap = function (key) {
    if (key === 'ca-khoa') return caKhoa();
    const vua = VUA; VUA = 0;
    const B = SD.map.find(b => b.key === key) || blockOf(vua || nextDay());
    document.body.classList.add('hub'); setActive('map'); stopAll();
    const ds = B.items.filter(x => x[0] === 'day').map(x => x[1]), F = viTri(ds.length), dn = ds.filter(isDone).length, het = dn === ds.length;
    const i = SD.map.indexOf(B), prev = SD.map[i - 1], next = SD.map[i + 1];
    const nd = nextDay(), xongKhoa = DAY_NS.every(isDone), nowK = xongKhoa ? -1 : ds.indexOf(nd);
    let last = -1; ds.forEach((n, k) => { if (isDone(n)) last = k; });
    const di = vua && ds.includes(vua) && isDone(vua) && (het || nowK >= 0);
    const fBe = nowK >= 0 ? F[nowK] : het ? 1 : last >= 0 ? F[last] : 0, fTu = di ? F[ds.indexOf(vua)] : fBe, coBe = nowK >= 0 || (het && (di || xongKhoa || blockOf(nd) === next));
    const road = line(POLY), be = at(fTu).p;
    const signs = ds.map((n, k) => { const open = dayOpen(n), done = isDone(n), now = k === nowK, p = at(F[k]).p;
      return `<button class="sign ${done ? 'done' : open ? 'open' : 'lock'} ${SHAPE[k % 3]} ${now && !di ? 'now' : ''}" data-n="${n}" type="button" style="left:${p[0]}%;top:${p[1]}%;--zc:${ZONE_C[(B.chang - 1) % 3]};--d:${(k * .04).toFixed(2)}s" title="Ngày ${n}: ${esc(tenNgay(n))}" aria-label="Ngày ${n}: ${esc(tenNgay(n))}${done ? ', đã xong' : open ? '' : ', chưa mở'}">
        <span class="sg-pole"></span><span class="sg-face"><b>${done ? '★' : n}</b></span>${open ? '' : '<span class="sg-lock">🔒</span>'}</button>`; }).join('');
    const B2 = xongKhoa ? null : blockOf(nd);
    app.innerHTML = `<div class="screen worldscr"><div class="world" style="--wbg:url('tai-nguyen/trang/the_gioi_canopy.webp')"><div class="wcanvas">
      <svg class="wroad" viewBox="0 0 160 90" preserveAspectRatio="none" aria-hidden="true"><path d="${road}" class="edge"/><path d="${road}" class="sand"/><path d="${last >= 0 || het ? toi(di ? fTu : het ? 1 : nowK >= 0 ? fBe : F[last]) : ''}" class="gold" id="bdVang"/><path d="${road}" class="dash"/></svg>
      <a class="wboard" href="#/ban-do/ca-khoa" style="left:28.5%;top:92%;--zc:${ZONE_C[(B.chang - 1) % 3]};text-decoration:none"><b>${esc(B.name)}</b><span>${esc(B.topic.split(' · ')[0])}</span></a>${signs}
      ${next ? `<a class="wfinal ${het ? 'on' : ''}" id="bdDich" href="#/ban-do/${next.key}" style="left:${END[0]}%;top:${END[1]}%"><span>${het ? '🏁' : '🚩'}</span><small>${esc(next.name)}</small></a>` : `<span class="wfinal ${het ? 'on' : ''}" style="left:${END[0]}%;top:${END[1]}%"><span>🏆</span><small>Về đích</small></span>`}
      ${coBe ? `<div class="wme" id="bdBe" style="left:${be[0]}%;top:${be[1]}%"><img src="${avaSrc()}" alt="Con đang ở đây"></div>` : ''}</div>
      <div class="whud"><span class="wh-name" style="--c:#1FA5A0">🌱 ${esc(B.name)} · ${esc(B.topic.split(' · ')[0])}</span><span class="wh-prog"><i style="width:${dn / ds.length * 100}%"></i><b>${dn}/${ds.length} ngày</b></span>${GV ? '<span class="wh-gv">Giáo viên</span>' : ''}
        ${B2 ? `<i class="wh-brk"></i><a class="wh-go" href="#/ngay/${nd}"><b>▶ ${P.days[nd] && Object.keys(P.days[nd].steps || {}).length ? 'Học tiếp!' : 'Học ngay!'}</b><span>${esc(B2.name)} · Ngày ${nd}: ${esc(tenNgay(nd))}</span></a>` : ''}</div>
      <div class="wbtns">${prev ? `<a class="wmbtn" href="#/ban-do/${prev.key}">◀<span>${esc(prev.name)}</span></a>` : ''}<a class="wmbtn" href="#/ban-do/ca-khoa">🗺️<span>Cả khoá</span></a>${next ? `<a class="wmbtn" href="#/ban-do/${next.key}">▶<span>${esc(next.name)}</span></a>` : ''}<button class="wmbtn" id="mapHelp" type="button">🔊<span>Hướng dẫn</span></button></div></div></div>`;
    app.querySelectorAll('.sign').forEach(b => b.onclick = () => { const n = +b.dataset.n; if (!dayOpen(n)) { sfx.no(); hd('lock'); toast(`Ngày ${n}: con học xong ngày ${DAY_NS[DAY_NS.indexOf(n) - 1]} để mở nhé 🔒`); return; } sfx.pop(); location.hash = '#/ngay/' + n; });
    document.getElementById('mapHelp').onclick = () => hd('map');
    const W = app.querySelector('.world'), Be = document.getElementById('bdBe');
    const cuon = () => { const x = Be || app.querySelector('.sign.now') || [...app.querySelectorAll('.sign.done')].pop(); if (W && x && W.scrollWidth > W.clientWidth + 4) W.scrollLeft = Math.max(0, x.offsetLeft - W.clientWidth / 2); };
    requestAnimationFrame(cuon);
    if (!di || !Be) return;
    /* bé đi trên đường sang ngày kế */
    const V = document.getElementById('bdVang'), dich = het ? 1 : fBe, T0 = performance.now() + 500, dai = REDUCED ? 1 : 2200, me = Be;
    const toiNoi = () => { if (!me.isConnected) return; sfx.win(); const s = het ? null : app.querySelector(`.sign[data-n="${nd}"]`); if (s) { s.classList.add('now'); toast(`Ngày ${nd} đã mở! 🎉`); } else if (next) toast(`Con đã xong ${B.name}! ${next.name} đã mở 🎉`); };
    const buoc = t => { if (!me.isConnected) return; const k = Math.max(0, Math.min(1, (t - T0) / dai)), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2, f = fTu + (dich - fTu) * e, p = at(f).p; me.style.left = p[0] + '%'; me.style.top = p[1] + '%'; V.setAttribute('d', toi(f)); cuon(); k < 1 ? requestAnimationFrame(buoc) : toiNoi(); };
    requestAnimationFrame(buoc);
  };

  /* học xong một ngày: nút chính dẫn con đi tiếp trên bản đồ */
  dayDone = function (n) {
    stopAll(); VUA = n; const ov = document.createElement('div'); ov.className = 'ls-cele'; ov.id = 'cnXong';
    const total = Object.values(dayState(n).steps).reduce((a, b) => a + b, 0), ex = rewardDay(n), het = DAY_NS.every(isDone), nd = nextDay(), B = blockOf(n), B2 = blockOf(nd);
    ov.innerHTML = `<div class="ls-cele-box sx-cele" role="dialog" aria-label="Con học xong ngày ${n}"><img class="ls-cele-img" src="tai-nguyen/trang/ls_man_khen.webp" alt=""><div class="ls-cele-stars">${SVG.star}${SVG.star}${SVG.star}</div>
      <h3>Con học xong ngày ${n} rồi!</h3><p>Con được <b>${total} sao</b> trong bài và <b>+${PTS.dayDone} sao</b> học xong ngày.</p>
      <div class="row"><a class="btn g cn-di" href="#/ban-do/${B ? B.key : ''}">${het ? '🏆 Xem bản đồ về đích' : `Đi tới ${B2 !== B ? esc(B2.name) + ' · ' : ''}Ngày ${nd} →`}</a><a class="btn y" href="#/qua">🎁 Phòng đổi quà</a></div>${ex.html}</div>`;
    document.body.appendChild(ov); ov.querySelectorAll('a').forEach(a => a.addEventListener('click', () => { stopAll(); ov.remove(); if (a.getAttribute('href') === location.hash) route(); })); confetti(44); sfx.win();
    (async () => { await hd('daydone'); for (const l of ex.lines) { if (!ov.isConnected) return; await wait(300); hdSay(l); await wait(2200); } if (!ov.isConnected) return; await wait(300); await hd('bye'); })();
  };
  const css = document.createElement('style');
  css.textContent = `.cn-di{font-size:clamp(20px,2.4vw,28px)!important;padding:12px 28px!important}.ls-cele .row{margin:10px 0}.wroad .gold{stroke-width:2.6}.sign{z-index:3}.sign.now{z-index:5}#bdBe img{width:4.4cqw;height:7.2cqw}
@media (max-width:820px) and (orientation:portrait){#bdBe img{width:clamp(34px,6cqw,60px);height:clamp(56px,10cqw,98px)}}`;
  document.head.appendChild(css);
})();
