// Ghi các chữ Hán xuất hiện trong web Canopy ngày 1–12 → out/web_chars_1_12.txt (dùng để kiểm chữ của wb_zh.py)
global.window = {};
require('../../canopy-data.js');
const fs = require('fs'), path = require('path');
const D = window.SD.days, set = new Set();
for (let n = 1; n <= 12; n++) for (const ch of JSON.stringify(D[String(n)]).match(/[\u4e00-\u9fff]/g) || []) set.add(ch);
fs.mkdirSync(path.join(__dirname, 'out'), { recursive: true });
fs.writeFileSync(path.join(__dirname, 'out', 'web_chars_1_12.txt'), [...set].join('') + '\n');
console.log('web ngày 1–12:', set.size, 'chữ');
