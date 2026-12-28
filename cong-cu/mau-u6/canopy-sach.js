/* =====================================================================
   CANOPY · SÁCH THAY TRUYỆN WEB (bản mẫu Unit 6, 28/12/2026)
   Bốn dạng bước mới: sach (đọc reader / big book), them (trang thêm), viet (con viết), ke (con kể lại).
   Nạp SAU seedling-app.js, seedling-bai-moi.js, canopy-thay.js. Chữ Hán: HanziWriter + NET_CHU (nét chữ Arphic).
   ===================================================================== */
Object.assign(T, {
  sach: { n: 'Đọc sách', ic: 'cx_o_story', sub: 'Sách của Unit', rules: ['Con nghe và xem từng trang sách.', 'Lần 1 nghe tiếng Anh, lần 2 nghe tiếng Trung.', 'Con chạm vào trang sách để nghe lại.'] },
  them: { n: 'Trang thêm', ic: 'cx_o_cards', sub: '2 trang mới', rules: ['Mỗi ngày có 2 trang mới, câu giống câu trong sách.', 'Con nghe tiếng Anh, rồi nghe tiếng Trung.', 'Hôm sau con nghe lại 2 trang này một lần nữa.'] },
  viet: { n: 'Con viết', ic: 'ls_o_do_con', sub: 'Tiếng Anh và chữ Hán', rules: ['Con chạm các chữ cái theo thứ tự để ghép thành từ.', 'Từ học tuần trước thì con tự gõ.', 'Cuối cùng con viết một từ chữ Hán: xem mẫu, tô nét, tự viết.'] },
  ke: { n: 'Con kể lại', ic: 'cx_o_speak', sub: 'Nhìn tranh, con tự kể', rules: ['Con nhìn trang sách và tự nói câu tiếng Anh.', 'Con nghe câu trong sách.', 'Rồi con nói lại bằng tiếng Trung.'] }
});
Object.assign(DAN, { sach: 'listen', them: 'listen', viet: 'turn', ke: 'turn' });

/* ---------- ĐỌC SÁCH / TRANG THÊM: từng trang, trọn tiếng Anh rồi trọn tiếng Trung ---------- */
R.sach = R.them = (step, body, day) => {
  const Sc = step.scenes, sach = step.type === 'sach'; let pass = 0, c = 0, playing = true;
  const line = () => { const s = Sc[c]; cap(pass ? '中文: ' + s.zh : 'EN: ' + s.en); return say(pass ? zh(s.zh, s.a_zh) : en(s.en, s.a_en)); };
  const draw = () => { const s = Sc[c], l = pass ? 'zh' : 'en'; dots(c, Sc.length);
    body.innerHTML = `<div class="sb ${l}${s.bia ? ' bia' : ''}"><div class="ls-xh"><span class="ls-tag ${l}">Nghe bằng ${pass ? 'tiếng Trung' : 'tiếng Anh'}</span><span>${s.bia ? 'Bìa sách' : sach ? 'Trang ' + s.so : s.lai ? 'Trang hôm qua, con nghe lại' : 'Trang mới'}</span></div>
      <button class="sb-page n${(s.imgs || [1]).length}" type="button" aria-label="Nghe lại trang này"><span class="sb-pic n${(s.imgs || [1]).length} ${s.kieu || ''}">${(s.imgs || [s.img]).map(i => `<img src="${esc(i)}" alt="">`).join('')}</span>
        <span class="sb-tx">${pass ? `<b class="zh">${rich(s.zh, 'zh', day.bg)}</b><small>${esc(s.py)}</small>` : `<b>${esc(s.en)}</b>`}</span></button>
      <div class="row ls-snav"><button class="ls-b" id="sPrev" aria-label="Trang trước" ${c === 0 ? 'disabled' : ''}>◀</button><button class="ls-b dark" id="sPlay">${playing ? '⏸ Dừng' : '▶ Nghe tiếp'}</button><button class="ls-b" id="sNext" aria-label="Trang sau">${c === Sc.length - 1 ? 'Xong ✓' : '▶▶'}</button></div></div>`;
    const go = d => { stopAll(); if (c + d >= Sc.length) return end(); c += d; playing = false; draw(); line(); };
    body.querySelector('#sPrev').onclick = () => { if (c) go(-1); }; body.querySelector('#sNext').onclick = () => go(1);
    body.querySelector('.sb-page').onclick = () => { stopAll(); if (playing) { playing = false; draw(); } line(); };
    body.querySelector('#sPlay').onclick = () => { playing = !playing; if (playing) auto(); else { stopAll(); draw(); } };
    const nx = Sc[c + 1]; if (nx) (nx.imgs || [nx.img]).forEach(i => { new Image().src = i; }); };
  const end = () => { stopAll(); dots(Sc.length, Sc.length); body.innerHTML = `<div class="ls-done"><b>${pass ? 'Con đã nghe đủ hai tiếng!' : 'Hết phần tiếng Anh!'}</b><span>${pass ? '' : 'Giờ mình nghe lại bằng tiếng Trung nhé.'}</span><div class="row"><button class="btn g" id="nx">${pass ? 'Xong ⭐' : 'Nghe bằng tiếng Trung →'}</button></div></div>`;
    body.querySelector('#nx').onclick = () => { sfx.ok(); star(); if (pass) return finish(); pass = 1; c = 0; playing = true; draw(); auto(); }; };
  async function auto() { const me = ++RUN;
    while (me === RUN) { draw(); await line(); if (me !== RUN) return; await wait(900); if (me !== RUN) return; if (c === Sc.length - 1) return end(); c++; } }
  X.replay = () => { stopAll(); line(); }; draw(); auto();
};

/* ---------- CON VIẾT: ghép chữ cái · gõ lại từ tuần trước · chữ Hán ---------- */
R.viet = (step, body) => {
  const Q = step.qs; let i = -1;
  const xong = async (q, my) => { star(); sfx.ok(); cap('EN: ' + (q.en || q.w) + (q.zh ? ' · 中文: ' + q.zh : '')); await say(en(q.en, q.a_en)); if (my !== RUN) return; if (q.zh) { await wait(250); await say(zh(q.zh, q.a_zh)); if (my !== RUN) return; } await hd('ok'); await wait(400); if (my === RUN) next(); };
  const khung = (q, nhan, duoi) => { body.innerHTML = `<div class="vt"><span class="ls-lab">${nhan} · ${i + 1}/${Q.length}</span><button class="vt-pic" type="button" id="pq" aria-label="Nghe lại từ">${pic(q.img, '', '')}<i>${SVG.spk}</i></button>${duoi}<div class="row"><button class="ls-b" id="nx">Bỏ qua ▶</button></div></div>`;
    body.querySelector('#nx').onclick = () => { stopAll(); next(); }; };
  function next() { stopAll(); i++; dots(i, Q.length); if (i >= Q.length) return finish(); ({ ghep, go, han })[Q[i].kieu](Q[i]); }

  function ghep(q) { const my = RUN, W = q.w.split(''); let k = 0, sai = 0, xg = false;
    let L = W.map((c, j) => [c, j]); do { L.sort(() => Math.random() - .5); } while (W.length > 2 && L.map(x => x[0]).join('') === q.w);
    khung(q, 'Ghép chữ cái thành từ', `<div class="vt-o" aria-label="Ô chữ">${W.map(() => '<b></b>').join('')}</div><div class="vt-chu">${L.map(x => `<button type="button" data-c="${x[0]}">${x[0]}</button>`).join('')}</div>`);
    const O = body.querySelectorAll('.vt-o b'), B = [...body.querySelectorAll('.vt-chu button')];
    const nghe = () => say(en(q.en, q.a_en)); X.replay = () => { hush(); nghe(); }; body.querySelector('#pq').onclick = X.replay; cap('Con nghe từ này, rồi chạm các chữ cái theo thứ tự'); nghe();
    B.forEach(b => b.onclick = () => { if (xg || b.disabled) return;
      if (b.dataset.c === W[k]) { sfx.pop(); O[k].textContent = W[k]; O[k].className = 'co'; pop(O[k]); b.disabled = true; B.forEach(x => x.classList.remove('goi')); k++; sai = 0;
        if (k === W.length) { xg = true; hush(); xong(q, my); } }
      else { sfx.no(); shake(b); if (++sai >= 2) { const g = B.find(x => !x.disabled && x.dataset.c === W[k]); g && g.classList.add('goi'); hopAdd(en(q.en, q.a_en)); cap('Chữ cái đang sáng là chữ tiếp theo'); } } }); }

  function go(q) { const my = RUN; let sai = 0, xg = false;
    khung(q, 'Con tự viết từ này', `<div class="vt-o" id="o"></div><form class="vt-go" id="f"><input id="vtIn" type="text" maxlength="${q.w.length}" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" lang="en" aria-label="Gõ từ tiếng Anh, ${q.w.length} chữ cái"><button class="btn g" type="submit">Kiểm tra</button></form><p class="vt-nhac" id="n">Từ này có ${q.w.length} chữ cái.</p>`);
    const I = body.querySelector('#vtIn'), O = body.querySelector('#o'), N = body.querySelector('#n');
    const ve = m => { O.innerHTML = q.w.split('').map((c, j) => `<b class="${m ? (I.value[j] || '').toLowerCase() === c ? 'co' : 'sai' : I.value[j] ? 'go' : ''}">${esc(I.value[j] || '')}</b>`).join(''); }; ve();
    const nghe = () => say(en(q.en, q.a_en)); X.replay = () => { hush(); nghe(); }; body.querySelector('#pq').onclick = X.replay; O.onclick = () => I.focus(); cap('Con nghe, rồi gõ từ tiếng Anh'); nghe(); I.oninput = () => ve();
    body.querySelector('#f').onsubmit = e => { e.preventDefault(); if (xg || !I.value.trim()) return;
      if (I.value.trim().toLowerCase() === q.w) { xg = true; I.blur(); hush(); ve(1); xong(q, my); return; }
      sfx.no(); shake(O); sai++; ve(1); if (sai === 1) hopAdd(en(q.en, q.a_en));
      N.innerHTML = sai === 1 ? 'Ô xanh là đúng rồi. Con sửa các ô đỏ nhé.' : `Con nhìn và viết lại nhé: <b>${esc(q.w)}</b>`; I.focus(); }; }

  function han(q) { const my = RUN, C = [...new Set(q.zh)]; let ci = 0, m = 0, w = null; const M = ['Xem mẫu', 'Tô nét', 'Tự viết'];
    khung(q, 'Con viết chữ Hán', `<div class="vt-tu"><b class="zh">${esc(q.zh)}</b><small>${esc(q.py)}</small></div><div class="vt-buoc">${M.map((t, j) => `<button type="button" data-m="${j}">${j + 1}. ${t}</button>`).join('')}</div><div class="vt-o4" id="hz"></div><p class="vt-nhac" id="n"></p>`);
    body.firstElementChild.classList.add('han'); const H = body.querySelector('#hz'), N = body.querySelector('#n'), B = body.querySelectorAll('.vt-buoc button');
    const nghe = () => say(zh(q.zh, q.a_zh)); X.replay = () => { hush(); nghe(); }; body.querySelector('#pq').onclick = X.replay; cap('中文: ' + q.zh); nghe();
    const px = H.clientWidth || 240;
    async function chay() { const c = C[ci], lan = m, me = {}; H._me = me; const con = () => H._me === me && my === RUN && H.isConnected; B.forEach((b, j) => { b.classList.toggle('on', j === m); b.classList.toggle('xong', j < m); });
      H.innerHTML = '<svg class="o4" viewBox="0 0 100 100" aria-hidden="true"><path d="M50 0V100M0 50H100M0 0L100 100M100 0L0 100"/></svg>'; const chu = C.length > 1 ? `Chữ ${ci + 1}/${C.length}. ` : '';
      w = HanziWriter.create(H, c, { width: px, height: px, padding: 14, showCharacter: false, showOutline: m < 2, strokeAnimationSpeed: 1.3, delayBetweenStrokes: 130, strokeColor: '#3A2A1A', radicalColor: '#E3262E', outlineColor: '#EAD9B8', drawingColor: '#1FA5A0', highlightColor: '#FFC72C', drawingWidth: 26, showHintAfterMisses: 2, charDataLoader: (x, ok) => ok(NET_CHU[x]) });
      const net = NET_CHU[c].strokes.length;
      if (m === 0) { N.textContent = chu + `Con nhìn thứ tự ${net} nét. Phần màu đỏ là bộ của chữ.`; await wait(300); if (!con()) return; await w.animateCharacter(); if (!con()) return; await wait(700); if (con()) { m = 1; chay(); } return; }
      N.textContent = chu + (m === 1 ? 'Con tô theo chữ mờ, từng nét một.' : 'Chữ mờ đã ẩn. Con tự viết, quên thì nét sẽ sáng lên.');
      w.quiz({ onCorrectStroke: () => sfx.pop(), onComplete: async () => { if (!con()) return; sfx.ok(); await wait(600); if (!con()) return; if (lan === 1) { m = 2; return chay(); } if (ci < C.length - 1) { ci++; m = 0; return chay(); } hush(); xong(q, my); } }); }
    B.forEach(b => b.onclick = () => { sfx.pop(); m = +b.dataset.m; chay(); }); chay(); }
  X.replay = () => {}; next();
};

/* ---------- CON KỂ LẠI: nhìn trang sách, tự nói rồi nghe câu trong sách ---------- */
R.ke = (step, body) => {
  const I = step.items; let i = 0;
  async function show() { stopAll(); const my = RUN; dots(i, I.length); if (i >= I.length) return finish(); const s = I[i];
    body.innerHTML = `<div class="sb"><span class="sb-pic n1"><img src="${esc(s.img)}" alt=""></span><div class="sx-microw"><div class="ls-mic idle" id="mic"><span class="ls-lv"></span>${SVG.mic}<b></b></div><span class="ls-lab" id="mt">Con kể trang này bằng tiếng Anh nhé!</span></div><div id="ans" class="sx-ans2"></div><div class="row"><button class="ls-b" id="nx">Bỏ qua ▶</button></div></div>`;
    body.querySelector('#nx').onclick = () => { i++; show(); }; X.replay = () => { hush(); return seq([en(s.en, s.a_en), zh(s.zh, s.a_zh)], 300); };
    await wait(500); if (my !== RUN) return; let how = await micTurn(body.querySelector('#mic'), my); if (how === 'gone' || my !== RUN) return; if (how === 'rec') star();
    const A = body.querySelector('#ans'); A.innerHTML = bub(s.en, 'en'); await say(en(s.en, s.a_en)); if (my !== RUN) return;
    body.querySelector('#mt').textContent = 'Giờ con kể bằng tiếng Trung nhé!'; how = await micTurn(body.querySelector('#mic'), my); if (how === 'gone' || my !== RUN) return; if (how === 'rec') star();
    A.innerHTML = bub(s.en, 'en') + bub(s.zh, 'zh', '', s.py); revealPy(body, 600); await say(zh(s.zh, s.a_zh)); if (my !== RUN) return; await wait(800); if (my === RUN) { i++; show(); } }
  show();
};
