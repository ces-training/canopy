/* CHỈ CHO BẢN XEM THỬ (nhánh xem-thu-u6): con giả đã học xong ngày 1–48, đang đứng ở ngày 49. Thanh "Cô xem thử" không có trên web thật. */
(function () {
  const lamLai = () => { P = { days: {}, stars: 480, hop: {}, name: 'Bé xem thử' }; for (let n = 1; n < 49; n++) P.days[n] = { steps: Object.fromEntries(SD.days[n].steps.map((_, j) => [j, 2])), done: true }; jGet(); save(); try { jMetrics(); badgesNew(); save(); } catch (e) {} };
  if (sget('cnp-xem-thu', '') !== 'u6-5') { sset('cnp-xem-thu', 'u6-5'); lamLai(); }
  const css = document.createElement('style');
  css.textContent = `.xt-co{position:fixed;right:14px;top:14px;z-index:60;display:flex;gap:8px;align-items:center;background:rgba(58,42,26,.9);color:#fff;border-radius:999px;padding:6px 8px 6px 16px;font:600 14px 'Baloo 2',sans-serif}.xt-co button{min-height:36px;border:0;border-radius:999px;padding:4px 14px;font:700 14px 'Baloo 2',sans-serif;background:#FFC72C;color:#3A2A1A}.xt-co button+button{background:#fff}body:not(:has(.worldscr)) .xt-co{display:none}
@media (max-width:820px){.xt-co{top:auto;bottom:calc(84px + env(safe-area-inset-bottom,0px));right:8px;left:8px;justify-content:center;padding:5px 8px;font-size:12px}.xt-co button{font-size:12px;padding:4px 10px}}`;
  document.head.appendChild(css);
  const d = document.createElement('div'); d.className = 'xt-co'; d.innerHTML = '<span>Cô xem thử</span><button type="button" id="xtXong">⏩ Coi như xong ngày này</button><button type="button" id="xtLai">↺ Về Ngày 49</button>'; document.body.appendChild(d);
  d.querySelector('#xtXong').onclick = () => { if (document.querySelector('.ls-cele,.splash')) return; const n = nextDay(), s = dayState(n); if (s.done) return; SD.days[n].steps.forEach((_, j) => { s.steps[j] = s.steps[j] || 2; }); s.done = true; save(); dayDone(n); };
  d.querySelector('#xtLai').onclick = () => { stopAll(); lamLai(); location.hash = '#/ban-do'; viewMap('u6'); };
  if (!location.hash || location.hash === '#/') location.hash = '#/ban-do';
})();
