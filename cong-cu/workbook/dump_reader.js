// Xuất 8 truyện Unit 1 (ngày web 5–12) NGUYÊN VẸN, đủ cảnh, theo thứ tự, cho reader A5: node dump_reader.js story/reader_u1.json
// Ngày 10 và 11 có bản Anh và bản Trung tách riêng: ghép theo cảnh Anh; bản Trung của ngày 10 tách câu theo dấu chấm.
global.window = {};
require('../../canopy-data.js');
const SD = window.SD, out = [];
const AU = SD.aumap || {};   // giọng có trong bảng chữ→file dù cảnh để trống a_zh/a_en
for (const d of [5, 6, 7, 8, 9, 10, 11, 12]) {
  const s = SD.days[d].steps.find(x => x.type === 'truyen');
  let panels;
  if (s.scenes) panels = s.scenes.map(x => ({ img: x.img, en: x.en, zh: x.zh, py: x.py, a_en: x.a_en, a_zh: x.a_zh }));
  else if (d === 10) {
    // bản Trung của ngày 10 chỉ có 2 cảnh, mỗi cảnh gồm vài câu. Tách theo câu để mỗi tranh đi với đúng phần lời của nó:
    //   cảnh Anh 0 "Monday…Friday: school"          ↔ zh0 câu 1  "星期一到星期五，Bông去学校。"
    //   cảnh Anh 1 "Saturday, Sunday: no school. At the weekend… pool" ↔ zh0 câu 2 + zh1 câu 1
    //   cảnh Anh 2 "On Sunday, they see the monkeys" ↔ zh1 câu 2-3
    const E = s.scenes_en, Z = s.scenes_zh;
    const cz0 = Z[0].zh.split('。'), cz1 = Z[1].zh.split('。');            // ['…学校', '…学校', '']  ['周末…玩', '星期天…猴子', '太好了！']
    const cp0 = Z[0].py.split(/(?<=[.!?]) /), cp1 = Z[1].py.split(/(?<=[.!?]) /);
    panels = [{ img: E[0].img, en: E[0].en, zh: cz0[0] + '。', py: cp0[0], a_en: E[0].a_en, a_zh: Z[0].a_zh },
              { img: E[1].img, en: E[1].en, zh: cz0[1] + '。' + cz1[0] + '。', py: cp0[1] + ' ' + cp1[0], a_en: E[1].a_en, a_zh: '' },
              { img: E[2].img, en: E[2].en, zh: cz1[1] + '。' + cz1[2], py: cp1.slice(1).join(' '), a_en: E[2].a_en, a_zh: Z[1].a_zh }];
  } else {   // ngày 11: cảnh Anh i ↔ cảnh Trung i+1 (cảnh Trung 0 là dòng tiêu đề thừa "今天星期几？—")
    const E = s.scenes_en, Z = s.scenes_zh;
    panels = E.map((e, i) => ({ img: e.img, en: e.en, zh: Z[i + 1].zh, py: Z[i + 1].py, a_en: e.a_en, a_zh: Z[i + 1].a_zh }));
  }
  for (const p of panels) {   // bù giọng thiếu từ bảng chữ→file (trừ ô 2 của ngày 10: giọng dùng chung với ô 3)
    if (!p.a_zh && p.zh && AU['zh:' + p.zh]) p.a_zh = AU['zh:' + p.zh];
    if (!p.a_en && p.en && AU['en:' + p.en]) p.a_en = AU['en:' + p.en];
  }
  out.push({ day: d, title: s.title, title_zh: s.title_zh || '', panels });
}
require('fs').writeFileSync(process.argv[2], JSON.stringify(out, null, 1));
console.log('đã ghi', out.length, 'truyện,', out.reduce((a, s) => a + s.panels.length, 0), 'cảnh');
