/* BUOI=7,8 để chọn buổi, NHANH=1 không đợi chữ chạy nét. Máy tự bấm → hết các buổi, kiểm lỗi JS, file thiếu, chữ tràn khung. node cong-cu/day-online/thu.js [thư mục ảnh] */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const goc = path.resolve(__dirname, '../..'), out = process.argv[2], K = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.mp3': 'audio/mpeg' };
(async () => {
  const sv = http.createServer((q, r) => { const f = path.join(goc, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': K[path.extname(f)] || 'text/plain' }); r.end(d); }); }).listen(8791);
  const br = await chromium.launch(), loi = []; let n = 0;
  const c = await br.newContext({ viewport: { width: 1366, height: 720 } }), p = await c.newPage();
  p.on('pageerror', e => loi.push('JS ' + e.message + ' ' + (e.stack || '').split('\n').slice(1, 4).join(' ').slice(0, 300))); p.on('response', r => { if (r.status() === 404) loi.push('404 ' + r.url()); });
  await p.addInitScript(() => { if (!localStorage['cday-lop']) localStorage['cday-lop'] = JSON.stringify(['Minh', 'An', 'Khôi', 'Bảo Ngọc', 'Tú', 'Linh']); });
  const DS = process.env.BUOI ? process.env.BUOI.split(',').map(Number) : fs.readdirSync(path.join(goc, 'day-online/bai')).map(f => +f.slice(1, 3)).sort((x, y) => x - y);
  for (const b of DS) {
    await p.goto(`http://localhost:8791/day-online/?b=${b}`); await p.waitForTimeout(500); const co = await p.evaluate(() => dung().length); let truoc = '';
    for (let i = 0; i < 400; i++) {
      const s = await p.evaluate(() => { const h = document.querySelector('#hop'), nd = h.querySelector('.nd'), R = h.getBoundingClientRect(), T = R.width / 1280; const tran = [...nd.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.width && getComputedStyle(e).visibility !== 'hidden' && !e.closest('svg') && !e.closest('.bh.phim, .tv-a') && (r.bottom > R.bottom + 2 || r.right > R.right - 6 || r.left < R.left + 6 || r.top < R.top - 2); }).slice(0, 2).map(e => e.className + ':' + e.textContent.slice(0, 30)); const ti = h.querySelector('.tieu'), nr = nd.firstElementChild.getBoundingClientRect(), tr = ti.getBoundingClientRect(); if (!ti.classList.contains('bia') && !h.querySelector('.bh.phim') && nr.top < tr.bottom - 4) tran.push('đè tiêu đề ' + Math.round((tr.bottom - nr.top) / T)); return { i: S.i, k: S.k, t: trang().t, m: trang().mode || '', tran }; });
      const id = `${b}-${s.i}-${s.k}`; if (id === truoc) break; truoc = id; n++; if (s.tran.length) loi.push(`tràn ${id} ${s.t}: ${s.tran.join(' | ')}`);
      if (out && (!process.env.LOAI || process.env.LOAI.split(",").includes(s.t))) { await p.waitForTimeout(s.t === 'write' ? (process.env.NHANH ? 60 : 4500) : 60); await p.screenshot({ path: `${out}/${b}-${String(s.i).padStart(2, '0')}-${String(s.k).padStart(2, '0')}-${s.t}${s.m}.png` }); }
      await p.keyboard.press('ArrowRight');
    }
    const cuoi = await p.evaluate(() => S.i); if (cuoi !== co - 1) loi.push(`buổi ${b} dừng ở ${cuoi}/${co}`);
  }
  console.log(n, 'nhịp;', loi.length, 'lỗi'); [...new Set(loi)].forEach(x => console.log(x)); await br.close(); sv.close();
})();
