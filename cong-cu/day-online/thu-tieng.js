/* Kiểm nút âm thanh: đọc, bấm lại dừng, sang trang im, tắt tiếng, to nhỏ, đọc chậm, Bảng của cô, chọn từ. node cong-cu/day-online/thu-tieng.js */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const goc = path.resolve(__dirname, '../..'), K = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.mp3': 'audio/mpeg' };
(async () => {
  const sv = http.createServer((q, r) => { const f = path.join(goc, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': K[path.extname(f)] || 'text/plain' }); r.end(d); }); }).listen(8792);
  const br = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }), c = await br.newContext({ viewport: { width: 1366, height: 720 } }), p = await c.newPage(); let hong = 0;
  p.on('pageerror', e => { hong++; console.log('JS', e.message); });
  const kt = (t, d) => { if (!d) hong++; console.log(d ? 'đạt ' : 'HỎNG', t); }, E = f => p.evaluate(f), cho = t => p.waitForTimeout(t), U = 'http://localhost:8792/day-online/?b=3';
  await p.goto(U); await cho(400); await E(() => { const i = dung().findIndex(x => x.t === 'tv'); di(i, 1); });
  await p.click('.tv-1 .loa.en'); await cho(120); kt('bấm loa thì đọc', await E(() => tieng && !tieng.paused && !!document.querySelector('.loa.dang')));
  await p.click('.tv-1 .loa.en'); kt('bấm lại thì dừng', await E(() => !tieng && !document.querySelector('.loa.dang')));
  await p.click('.tv-1 .loa.zh'); await cho(80); await p.keyboard.press('ArrowRight'); kt('bấm tiếp thì im', await E(() => !tieng));
  await p.keyboard.press('ArrowRight'); await p.keyboard.press('s'); await p.click('.tv-1 .loa.en'); await cho(80); kt('đọc chậm', await E(() => tieng && tieng.playbackRate < .8)); await cho(2600); kt('đọc hết thì nút về cũ', await E(() => !tieng && !document.querySelector('.loa.dang')));
  await p.keyboard.press('m'); await p.click('.tv-1 .loa.en'); kt('tắt tiếng: loa không kêu, có lời nhắc', await E(() => !tieng && !!document.querySelector('.bao'))); await p.keyboard.press('m');
  await p.locator('#am-to').fill('0.4'); await p.click('.tv-1 .loa.en'); await cho(80); kt('to nhỏ', await E(() => tieng && Math.abs(tieng.volume - .4) < .01)); await E(() => amIm());
  await E(() => di(dung().findIndex(x => x.t === 'bh'))); await cho(900); await p.click('[data-bhx=phat]'); await cho(1500); await p.keyboard.press('m'); kt('bài hát: tắt tiếng mà phim vẫn chạy', await E(() => HATP.a && !HATP.a.paused && HATP.a.muted && Math.abs(HATP.a.volume - .4) < .01));
  const q = await c.newPage(); await q.goto(U + '&co=1'); await cho(500); await q.click('[data-x=tat]'); await cho(300); kt('Bảng của cô mở lại tiếng', await E(() => !HATP.a.muted && !S.am.tat)); await q.close();
  await E(() => di(dung().findIndex(x => x.t === 'tv'))); kt('rời trang thì bài hát dừng', await E(() => HATP.a.paused)); const n1 = await E(() => nhip(trang()));
  await p.click('[data-chon]'); await p.click('[data-w="pool"]'); await p.click('[data-w="red"]'); await p.click('.phu .x'); kt('ẩn hai từ', await E(() => tvBuoc(trang()).every(b => !b.w.some(x => ['pool', 'red'].includes(x.en)))) && n1 - await E(() => nhip(trang())) === 2);
  await p.reload(); await cho(400); kt('mở lại vẫn nhớ từ đã ẩn, tiếng đã mở', await E(() => tvAn().length === 2 && !S.am.tat));
  await E(() => { di(dung().findIndex(x => x.t === 'tv'), 18); }); await p.click('[data-to="8"]'); kt('phóng to một thẻ', await E(() => document.querySelector('.tv-1 .en span')?.textContent === 'weekend')); await p.keyboard.press('ArrowRight'); kt('bấm tiếp về lại bảng', await E(() => !!document.querySelector('.tv-l')));
  await E(() => { const i = dung().findIndex(x => x.t === 'hieu'); di(i, 0); }); await p.click('[data-xl]'); kt('xem lại câu trong truyện', await E(() => !!document.querySelector('.h-p img') && !document.querySelector('.h-o .dung')));
  await E(() => { const i = dung().findIndex(x => x.t === 'song'); di(i, 0); }); await p.click('[data-phat]'); await E(() => { document.querySelector('.man-v iframe').dataset.cu = 1; }); await E(() => dat({ log: [0] })); kt('bấm tên con, video không chạy lại', await E(() => document.querySelector('.man-v iframe').dataset.cu === '1'));
  await p.keyboard.press('ArrowRight'); kt('từ video sang trang sau', await E(() => trang().t !== 'song' && !document.querySelector('iframe')));
  console.log(hong ? hong + ' chỗ hỏng' : 'đạt hết'); await br.close(); sv.close();
})().catch(e => { console.log('HỎNG', e.message.slice(0, 300)); process.exit(1); });
