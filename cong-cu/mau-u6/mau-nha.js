/* Trang mở đầu riêng cho BẢN MẪU Unit 6 (không đưa lên web của con). */
(function () {
  const css = document.createElement('style');
  css.textContent = `.sd-btn[data-k=map],.sd-btn[data-k=hop],.sd-btn[data-k=qua],#sdKid{display:none!important}
.mn{max-width:1100px;margin:0 auto;padding:18px max(16px,env(safe-area-inset-right,0px)) 60px max(16px,env(safe-area-inset-left,0px))}.mn h1{font-size:clamp(30px,5vw,46px);line-height:1.08;margin:4px 0 8px}.mn p{font-family:'Be Vietnam Pro',sans-serif;font-size:16px;line-height:1.55;margin:0 0 8px;max-width:70ch}
.mn-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:16px;margin-top:18px}
.mn-d{display:flex;flex-direction:column;background:#fff;border:3px solid var(--line);border-radius:22px;overflow:hidden;text-decoration:none;box-shadow:var(--shadow)}.mn-d>img{width:100%;aspect-ratio:16/10;object-fit:cover}
.mn-d div{padding:12px 14px 14px;font-family:'Be Vietnam Pro',sans-serif;font-size:14px;line-height:1.5}.mn-d b{display:block;font:700 21px/1.2 'Baloo 2',sans-serif;margin-bottom:4px}.mn-d .p{display:inline-block;margin-top:8px;font-weight:600;color:#0D6F6B}`;
  document.head.appendChild(css);
  const SAO = { 49: 'Reader 1, trang 1–6', 50: 'Reader 1, trang 7–12', 51: 'Reader 1 trọn quyển + truyện web Job Day', 52: 'Big book, lần 1', 53: 'Reader 2, trang 1–6', 54: 'Reader 2, trang 7–12', 55: 'Reader 2 trọn quyển', 56: 'Big book, lần 2 + con kể lại' };
  const nha = () => { document.body.classList.add('hub'); setActive('home'); stopAll();
    app.innerHTML = `<div class="mn"><h1>Unit 6: học bằng sách</h1><p>Bản mẫu 8 ngày tự học (ngày web 49–56) để cô bấm thử. Mọi bước đều mở sẵn, bấm bước nào trước cũng được.</p><p>Bước mới: <strong>Đọc sách</strong>, <strong>Trang thêm</strong>, <strong>Con viết</strong>, <strong>Gọi lại</strong> 6 từ, và <strong>Con kể lại</strong> ở ngày cuối. ${SD.may_n} câu chưa thu giọng đang dùng giọng máy của trình duyệt.</p>
      <div class="mn-g">${Object.keys(SD.days).map(n => { const d = SD.days[n]; return `<a class="mn-d" href="#/ngay/${n}"><img src="${esc(d.hero)}" alt=""><div><b>Ngày ${+n - 48}</b>${esc(d.t)}<br><small>${esc(SAO[n])}</small><br><span class="p">${d.steps.length} bước, khoảng ${d.phut} phút</span></div></a>`; }).join('')}</div></div>`; };
  viewHome = nha; viewMap = nha;
  /* giọng gói theo ngày: tải khi con vào ngày đó */
  window.GOI_AM = window.GOI_AM || {}; const DA = {}, URLS = {}, phat = playFile;
  const mo = s => { const b = atob(s.split(',')[1]), a = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) a[i] = b.charCodeAt(i); return URL.createObjectURL(new Blob([a], { type: 'audio/mpeg' })); };
  playFile = async src => { const g = GOI_AM[src]; if (!g) return phat(src); const my = RUN, r = await phat(URLS[src] = URLS[src] || mo(g)); return r === false && my === RUN ? phat(g) : r; };
  const tai = n => DA[n] = DA[n] || new Promise(ok => { const s = document.createElement('script'); s.src = `mau/am-${n}.js`; s.onload = () => { if (window.GOI_ANH) SD.days[n] = JSON.parse(JSON.stringify(SD.days[n]), (k, v) => typeof v === 'string' && GOI_ANH[v] || v); DA[n].xong = 1; ok(); }; s.onerror = () => { DA[n].xong = 1; ok(); }; document.head.appendChild(s); });
  const xem = viewDay, buoc = playStep;
  viewDay = (n, sub) => { if (SD.days[n]) tai(n); xem(n, sub); const k = document.querySelector('.dy-in .ls-kick'); if (k) k.textContent = `Unit 6 Jobs · Ngày ${n - 48}/8`; };
  playStep = (n, k) => { if (DA[n] && DA[n].xong) return buoc(n, k); const h = location.hash; app.innerHTML = '<div class="mn"><p>Đang tải giọng đọc của ngày này…</p></div>'; tai(n).then(() => { if (location.hash === h) buoc(n, k); }); };
  if (!document.querySelector('.splash')) route();
})();
