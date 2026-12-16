// Thử trang quản trị Canopy: máy chủ = NGUYÊN Code.gs chạy trong Node (lớp giả Google), trình duyệt = Chromium.
// Chạy: node cong-cu/kiem-tra-quan-tri/test_quan_tri.js   (cần playwright; ảnh chụp lưu ở thư mục tạm của máy)
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const { makeServer } = require('./gas_shim.js');
const ROOT = path.resolve(__dirname, '..', '..'), PORT = 8765, SHOT = path.join(require('os').tmpdir(), 'qtl_shots') + path.sep;
fs.mkdirSync(SHOT, { recursive: true });
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.webp': 'image/webp', '.png': 'image/png', '.mp3': 'audio/mpeg', '.json': 'application/json' };
const srv = http.createServer((req, res) => {
  let u = decodeURIComponent(req.url.split('?')[0]); if (u.endsWith('/')) u += 'index.html';
  const f = path.join(ROOT, u); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end('404'); }
  res.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
});
let gas, PIN;
let fails = 0; const ok = (c, m) => { console.log((c ? 'ĐẠT  ' : 'LỖI  ') + m); if (!c) fails++; };
const wait = ms => new Promise(r => setTimeout(r, ms));

async function run(vp, tag) {
  gas = makeServer(ROOT + '/apps-script/Code.gs'); gas.setup(); PIN = String(gas.rows('CaiDat').find(r => r.lop === 'sd').pin);
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: vp, deviceScaleFactor: 1 }); const page = await ctx.newPage();
  const errs = [], bad = [], posts = [];
  page.on('pageerror', e => errs.push('pageerror ' + e.message));
  page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|ERR_FAILED|net::/.test(m.text())) errs.push('console ' + m.text()); });
  page.on('response', r => { if (r.status() >= 400 && !/favicon/.test(r.url())) bad.push(r.status() + ' ' + r.url()); });
  await page.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await page.route(/script\.google\.com/, async route => {
    const body = route.request().postData() || '';
    let out; try { out = route.request().method() === 'POST' ? gas.post(body) : gas.get(Object.fromEntries(new URL(route.request().url()).searchParams)); } catch (e) { out = { ok: false, err: 'LỖI GIẢ ' + e.message }; }
    posts.push(body.slice(0, 60)); route.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify(out) });
  });
  await page.addInitScript(() => { window.__print = 0; window.print = () => { window.__print++; }; window.confirm = () => true; window.prompt = (m, d) => 'Tên mới thử'; });
  const base = 'http://localhost:' + PORT + '/';
  await page.goto(base + 'quan-tri-lop/'); await page.waitForSelector('.login');
  ok((await page.textContent('h1')) === 'Quản trị lớp Canopy', `[${tag}] trang đăng nhập có tiêu đề Canopy`);
  ok(!(await page.$('.lopsw')), `[${tag}] không còn nút chọn lớp`);
  await page.fill('#pin', '000000'); await page.click('#lf button'); await page.waitForFunction(() => /Sai mã PIN/.test(document.querySelector('#lerr').textContent));
  ok(true, `[${tag}] PIN sai bị từ chối ("Sai mã PIN")`);
  await page.fill('#pin', PIN); await page.click('#lf button'); await page.waitForSelector('#nav button');
  ok(/Canopy 60 buổi · Quản trị lớp Canopy/.test(await page.title()), `[${tag}] tiêu đề trang: ${await page.title()}`);
  ok((await page.$$eval('#nav button', b => b.length)) === 6, `[${tag}] 6 mục điều hướng`);
  ok(/0\/60/.test(await page.textContent('.tiles')), `[${tag}] ô "0/60 buổi đã dạy"`);
  await page.screenshot({ path: SHOT + tag + '_1_tongquan.png', fullPage: true });

  // --- Tài khoản con
  await page.click('[data-tab=tk]'); await page.waitForSelector('#tkNew');
  await page.fill('#tkNew', 'Minh An\nGia Khôi\nBảo Linh\nTuệ Lâm'); await page.click('#tkAdd'); await page.waitForSelector('code.pin');
  const pins = await page.$$eval('code.pin', e => e.map(x => x.textContent));
  ok(pins.length === 4 && pins.every(p => /^\d{4}$/.test(p)), `[${tag}] tạo 4 tài khoản, mỗi con PIN 4 số: ${pins.join(',')}`);
  ok(gas.rows('HocSinh').filter(r => r.lop === 'sd').length === 4, `[${tag}] Sheet có 4 dòng HocSinh lớp sd`);
  await page.click('#tkPrint'); await wait(300);
  ok((await page.evaluate(() => window.__print)) === 1, `[${tag}] nút In thẻ gọi in 1 lần`);
  const card = await page.evaluate(() => ({ n: document.querySelectorAll('.pcard').length, qr: document.querySelectorAll('.pc-qr svg').length, t: document.querySelector('.pc-h').textContent }));
  ok(card.n === 4 && card.qr === 4, `[${tag}] 4 thẻ in, 4 mã QR · "${card.t}"`);
  await page.screenshot({ path: SHOT + tag + '_2_taikhoan.png', fullPage: true });

  // --- Học sinh: link riêng
  await page.click('[data-tab=hs]'); await page.waitForSelector('.kitem'); await page.click('.kitem');
  await page.waitForSelector('[data-copy]');
  const kid0 = gas.rows('HocSinh')[0], link = await page.getAttribute('[data-copy]', 'data-copy');
  ok(link === base + '?con=' + kid0.id || /\?con=[A-Z0-9]+$/.test(link) && link.startsWith(base), `[${tag}] link gửi ba mẹ: ${link.replace(/\?con=.*/, '?con=…')}`);
  ok(!/quan-tri-lop|seedling|little-seed/.test(link), `[${tag}] link trỏ web học ở thư mục gốc (không lẫn quan-tri-lop)`);
  await page.fill('#nt', 'Hôm nay con dám nói cả câu một mình'); await page.fill('#nb', '3'); await page.click('[data-addnote]');
  await page.waitForFunction(() => document.querySelectorAll('.note').length === 1);
  ok(gas.rows('GhiChu').length === 1 && gas.rows('GhiChu')[0].lop === 'sd', `[${tag}] ghi chú được ghi vào tab GhiChu (lớp sd)`);
  await page.click('[data-delnote]'); await page.waitForFunction(() => !document.querySelector('.note')); await wait(200);
  ok(gas.rows('GhiChu').filter(r => !r.xoa).length === 0, `[${tag}] xoá ghi chú`);
  await page.click('[data-ren]'); await wait(500);
  ok(gas.rows('HocSinh').some(r => r.ten === 'Tên mới thử'), `[${tag}] đổi tên con ghi vào Sheet`);

  // --- Điểm danh
  await page.click('[data-tab=dd]'); await page.waitForSelector('#ds');
  const opts = await page.$$eval('#ds option', o => o.map(x => x.textContent));
  ok(opts.length === 60 && /^Buổi 1 ·/.test(opts[0]) && /^Buổi 60 ·/.test(opts[59]), `[${tag}] chọn buổi gồm 60 buổi: "${opts[0].slice(0, 40)}" … "${opts[59].slice(0, 40)}"`);
  await page.selectOption('#ds', '3'); await page.waitForTimeout(100);
  ok(/Thứ trong tuần/.test(await page.textContent('#main')), `[${tag}] buổi 3 hiện nội dung 2 ngày web 5–6`);
  const prev = await page.$$eval('a.ghost', a => a.map(x => x.getAttribute('href')).filter(h => /ngay/.test(h || '')));
  ok(prev.length >= 1 && /\?gv=1#\/ngay\/5$/.test(prev[0]), `[${tag}] link xem trước ngày web: ${prev[0]}`);
  await page.fill('#kg', '2026-12-01'); await page.click('#kgs'); await wait(300);
  ok(gas.rows('CaiDat').find(r => r.lop === 'sd').khai_giang !== '', `[${tag}] lưu ngày khai giảng`);
  await page.click('#allc'); await page.click('[data-lv$="|tg"]'); await page.click('[data-lv$="|tg"]'); await page.fill('[data-nt]', 'hăng hái'); await page.click('#dsave');
  await page.waitForFunction(() => /Buổi này đã có dữ liệu/.test(document.querySelector('#dstat').textContent));
  ok(gas.rows('BuoiHS').filter(r => +r.buoi === 3).length === 4 && gas.rows('BuoiLop').some(r => +r.buoi === 3 && r.da_day), `[${tag}] lưu buổi 3: 4 dòng BuoiHS + 1 dòng BuoiLop`);
  await page.screenshot({ path: SHOT + tag + '_3_diemdanh.png', fullPage: true });

  // --- Tổng quan sau khi có dữ liệu
  await page.click('[data-tab=tq]'); await page.waitForSelector('.tiles');
  const tq = await page.textContent('#main');
  ok(/1\/60/.test(tq) && /Buổi tiếp theo · Buổi 4/.test(tq), `[${tag}] tổng quan: 1/60 buổi đã dạy, buổi tiếp theo là buổi 4`);
  ok(/web ngày 7–8/.test(tq), `[${tag}] buổi 4 đi với web ngày 7–8`);
  ok(/vạch đen: tiến độ theo lịch/.test(tq), `[${tag}] có vạch tiến độ theo lịch (đã có ngày khai giảng)`);
  await page.screenshot({ path: SHOT + tag + '_4_tongquan2.png', fullPage: true });

  // --- Sao & quà
  await page.click('[data-tab=sq]'); await page.waitForSelector('#pall'); await page.click('#pall'); await page.fill('#sn', '2'); await page.click('#give');
  await page.waitForFunction(() => /Đã thưởng 2/.test(document.querySelector('#toast').textContent)); await wait(400);
  ok(gas.rows('Thuong').length === 4 && gas.rows('Thuong').every(r => +r.n === 2), `[${tag}] thưởng 2 sao cho cả lớp (4 dòng Thuong)`);
  await page.fill('#nk', 'Bạn mới thêm'); await page.click('#addk'); await wait(500);
  ok(gas.rows('HocSinh').some(r => r.ten === 'Bạn mới thêm'), `[${tag}] thêm bạn mới`);

  // --- Tài nguyên
  await page.click('[data-tab=tn]'); await page.waitForSelector('.rgrp');
  const tn = await page.textContent('#main');
  ok(/Bản đồ 120 ngày học/.test(tn) && /Web học Canopy/.test(tn) && /Bảng của cô/.test(tn), `[${tag}] tài nguyên có link web Canopy`);
  ok(!/Seedling|Little Seed|kịch bản 48/i.test(tn.replace(/Ôn quét Seedling/g, '')), `[${tag}] tài nguyên không còn chữ Seedling/Little Seed`);
  const dayLinks = await page.$$eval('.chips a', a => a.map(x => x.getAttribute('href')));
  ok(dayLinks.length === 180 && dayLinks[0].endsWith('#/ngay/1') && dayLinks[1].endsWith('#/ngay/3') && dayLinks[179].endsWith('#/ngay/120'), `[${tag}] 60 nút buổi + 120 nút ngày (${dayLinks.length}); buổi 2 → ngày 3`);
  ok(dayLinks.every(h => h.startsWith('../?gv=1#/ngay/')), `[${tag}] link ngày web đúng dạng ../?gv=1#/ngay/N`);
  await page.click('#tnew'); await page.fill('#tt', 'Thư mục thử'); await page.fill('#tu', 'https://example.com/thu'); await page.click('#tsave'); await wait(400);
  ok(gas.rows('TaiNguyen').some(r => r.ten === 'Thư mục thử' && r.lop === 'sd'), `[${tag}] thêm link riêng vào TaiNguyen`);
  await page.screenshot({ path: SHOT + tag + '_5_taiguyen.png', fullPage: true });

  // --- cuộn ngang trên điện thoại
  const ov = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  ok(ov <= 1, `[${tag}] không cuộn ngang cả trang (lệch ${ov}px)`);

  // --- đổi tab sau khi tải lại: PIN còn trong phiên
  await page.reload(); await page.waitForSelector('#nav button');
  ok(true, `[${tag}] tải lại vẫn ở trong (PIN nhớ trong tab)`);
  await page.click('#logout'); await page.waitForSelector('.login');
  ok(true, `[${tag}] nút Thoát về trang đăng nhập`);

  ok(errs.length === 0, `[${tag}] không lỗi JS/console${errs.length ? ': ' + errs.join(' | ') : ''}`);
  ok(bad.length === 0, `[${tag}] không file 404${bad.length ? ': ' + bad.join(' | ') : ''}`);
  await br.close(); return posts.length;
}

// ---- Lớp KHÔNG đặt PIN (ô pin ở CaiDat để trống): trang quản trị và Bảng của cô vào thẳng
async function khongPin() {
  gas = makeServer(ROOT + '/apps-script/Code.gs'); gas.setup();
  gas.setCell('CaiDat', 'lop', 'sd', 'pin', '');
  ok(gas.get({ action: 'ping' }).v === 8, '[không PIN] máy chủ báo bản 8');
  ok(gas.post(JSON.stringify({ action: 'qt_tai', lop: 'sd', pin: '' })).ok === true, '[không PIN] qt_tai không PIN: được');
  ok(gas.post(JSON.stringify({ action: 'qt_tai', lop: 'khong-co', pin: '' })).ok === false, '[không PIN] lớp chưa có dòng trong CaiDat vẫn bị từ chối');
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 1100, height: 800 } }); const page = await ctx.newPage(); const errs = [];
  page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|ERR_FAILED|net::|404/.test(m.text())) errs.push(m.text()); });
  await page.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await page.route(/script\.google\.com/, async route => { const body = route.request().postData() || ''; const out = route.request().method() === 'POST' ? gas.post(body) : gas.get(Object.fromEntries(new URL(route.request().url()).searchParams)); route.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify(out) }); });
  const base = 'http://localhost:' + PORT + '/';
  await page.goto(base + 'quan-tri-lop/'); await page.waitForSelector('#nav button');
  ok(!(await page.$('.login')), '[không PIN] trang quản trị vào thẳng, không hiện ô nhập PIN');
  ok(await page.$eval('#logout', b => b.hidden), '[không PIN] không có nút Thoát');
  await page.click('[data-tab=tk]'); await page.fill('#tkNew', 'An Nhiên'); await page.click('#tkAdd'); await page.waitForSelector('code.pin');
  ok(gas.rows('HocSinh').length === 1, '[không PIN] tạo tài khoản con được khi không có PIN lớp');
  // Bảng của cô trên web học
  await page.goto(base + '#/co'); await page.waitForSelector('.coscr');
  await page.waitForFunction(() => !!document.querySelector('.co-tabs, [data-ctab], .co-body .co-grid, #coGive, .co-body table, .co-body .kid') || !document.querySelector('.co-login'), null, { timeout: 8000 }).catch(() => {});
  ok(!(await page.$('.co-login')), '[không PIN] Bảng của cô vào thẳng, không hiện ô PIN');
  // bật PIN lại giữa chừng → trang quản trị phải đòi PIN
  gas.setCell('CaiDat', 'lop', 'sd', 'pin', '2468');
  await page.goto(base + 'quan-tri-lop/'); await page.waitForSelector('.login');
  ok(true, '[có PIN lại] đặt PIN vào ô thì trang quản trị đòi PIN');
  await page.goto(base + '#/co'); await page.waitForSelector('.co-login');
  ok(!(await page.textContent('.co-login')).includes('Sai mã'), '[có PIN lại] Bảng của cô hiện ô PIN, không báo lỗi lúc mới vào');
  await page.fill('#coPin', '2468'); await page.press('#coPin', 'Enter'); await page.waitForFunction(() => !document.querySelector('.co-login'), null, { timeout: 8000 });
  ok(true, '[có PIN lại] nhập đúng PIN thì vào Bảng của cô');
  ok(errs.length === 0, '[không PIN] không lỗi JS' + (errs.length ? ': ' + errs.join('|') : '')); await br.close();
}
async function demo() {
  const br = await chromium.launch(); const page = await (await br.newContext({ viewport: { width: 1100, height: 800 } })).newPage(); const errs = [];
  page.on('pageerror', e => errs.push(e.message)); await page.route(/fonts\./, r => r.abort()); await page.route(/script\.google\.com/, r => { errs.push('GỌI MÁY CHỦ TRONG DEMO'); r.abort(); });
  await page.goto('http://localhost:' + PORT + '/quan-tri-lop/?demo=1'); await page.waitForSelector('#nav button');
  const t = await page.textContent('#main'); ok(/8/.test(t) && /Chế độ xem thử/.test(await page.textContent('#banner')), '[demo] ?demo=1 vào thẳng, có biểu ngữ xem thử, 8 bạn ví dụ');
  await page.click('[data-tab=dd]'); await page.waitForSelector('#ds'); await page.click('#allc'); await page.click('#dsave'); await page.waitForFunction(() => /đã có dữ liệu/.test(document.querySelector('#dstat').textContent));
  await page.screenshot({ path: SHOT + 'demo.png', fullPage: true });
  ok(errs.length === 0, '[demo] không lỗi, không gọi máy chủ thật' + (errs.length ? ': ' + errs.join('|') : '')); await br.close();
}
(async () => {
  await new Promise(r => srv.listen(PORT, r));
  await run({ width: 1280, height: 900 }, 'may-tinh');
  await run({ width: 390, height: 844 }, 'dien-thoai');
  await demo();
  await khongPin();
  srv.close(); console.log(fails ? `\n${fails} LỖI` : '\nTẤT CẢ ĐẠT'); process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
