// Xuất lời truyện (Anh, Trung, pinyin) của các ngày web cần dùng cho trang truyện tranh workbook.
// node dump_story.js story/story_text.json ; tên Leo thống nhất theo lời Anh (chị Duyên chọn 17/12/2026).
global.window = {};
require('../../canopy-data.js');
const SD = window.SD, out = {};
for (const d of [5, 6, 7, 8, 9, 10, 11, 12]) {
  const s = SD.days[d].steps.find(x => x.type === 'truyen');
  (s.scenes || []).forEach((x, i) => {
    out[d + '.' + (i + 1)] = {
      en: x.en,
      zh: (x.zh || '').replace(/Xiaomei/g, 'Leo'),
      py: (x.py || '').replace(/Xiaomei\s*/g, 'Leo').replace(/\s+。/g, '。'),
    };
  });
}
require('fs').writeFileSync(process.argv[2], JSON.stringify(out, null, 1));
console.log('đã ghi', Object.keys(out).length, 'cảnh');
