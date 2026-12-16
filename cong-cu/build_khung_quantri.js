// Sinh quan-tri-lop/khung.js: danh sách 60 buổi của lớp Canopy, mỗi buổi đi với 2 ngày web (2n-1, 2n).
// Chạy ở gốc kho:  node cong-cu/build_khung_quantri.js   (đọc canopy-data.js, đừng sửa khung.js bằng tay)
const fs = require('fs');
global.window = {}; require('../canopy-data.js');
const D = window.SD.days;
const N = Object.keys(D).length;                       // 120 ngày web
if (N % 2) throw new Error('Số ngày web phải chẵn: ' + N);
const short = s => String(s || '').replace(/\s+/g, ' ').trim();
const sec = n => window.SD.map.find(m => m.items.some(it => it[0] === 'day' && it[1] === n));   // chặng/unit chứa ngày n
const unitOf = d => (/^\d+$/.test(String(d.unit)) ? String(d.unit) : 'Ôn');
// bỏ các đoạn đầu lặp lại tên unit / chủ đề trong tiêu đề ngày, giữ phần nội dung
const body = (d, m) => {
  const drop = new Set([short(m.name), short(m.topic.split('·')[0]), 'Unit ' + d.unit, 'Cuối khóa', 'Cuối khoá', 'Lễ hội', 'Mở khóa', 'Mở khoá']);
  const parts = short(d.t).split(' · ').filter(x => !drop.has(x));
  return (parts.slice(0, 2).join(' · ') || short(d.t));
};
const cut = (s, k) => (s.length <= k ? s : s.slice(0, k - 1).replace(/\s+\S*$/, '') + '…');
const out = [];
for (let n = 1; n <= N / 2; n++) {
  const a = D[2 * n - 1], b = D[2 * n], m = sec(a.n), u = unitOf(a);
  const vai = /^\d+$/.test(u) ? m.name + ' · ' + short(m.topic.split('·')[0]) : short(m.name) + (m.key === 'mo' || m.key === 'cuoi' || m.key === 'le' ? '' : ' · ' + short(m.topic.split('·')[0]));
  const t = cut(body(a, m), 85) + '  →  ' + cut(body(b, sec(b.n)), 85);
  out.push({ n, tuan: a.week, u, vai, t, days: [2 * n - 1, 2 * n] });
}
fs.writeFileSync(__dirname + '/../quan-tri-lop/khung.js', '/* sinh bởi cong-cu/build_khung_quantri.js, đừng sửa tay */\nwindow.KHUNG = ' + JSON.stringify({ sd: out }) + ';\n');
console.log('buổi', out.length, 'tuần cuối', out[out.length - 1].tuan);
