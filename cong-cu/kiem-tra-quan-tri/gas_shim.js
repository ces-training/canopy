// Lớp giả của Google Apps Script để chạy NGUYÊN Code.gs của máy chủ Canopy trong Node (kiểm thử, không đụng Google).
const fs = require('fs'), vm = require('vm');
function makeServer(codePath) {
  const sheets = {};
  const cell = (d, r, c) => (d[r - 1] && d[r - 1][c - 1] !== undefined ? d[r - 1][c - 1] : '');
  class Range {
    constructor(sh, r, c, nr, nc) { this.sh = sh; this.r = r; this.c = c; this.nr = nr; this.nc = nc; }
    getValues() { const o = []; for (let i = 0; i < this.nr; i++) { const row = []; for (let j = 0; j < this.nc; j++) row.push(cell(this.sh.d, this.r + i, this.c + j)); o.push(row); } return o; }
    setValues(v) { v.forEach((row, i) => row.forEach((x, j) => this.sh.put(this.r + i, this.c + j, x))); return this; }
    setValue(x) { for (let i = 0; i < this.nr; i++) for (let j = 0; j < this.nc; j++) this.sh.put(this.r + i, this.c + j, x); return this; }
    setNumberFormat() { return this; } setFontWeight() { return this; } setBackground() { return this; }
  }
  class Sheet {
    constructor(n) { this.n = n; this.d = []; }
    put(r, c, x) { while (this.d.length < r) this.d.push([]); const row = this.d[r - 1]; while (row.length < c) row.push(''); row[c - 1] = x; }
    getLastRow() { let m = 0; this.d.forEach((row, i) => { if (row.some(x => x !== '')) m = i + 1; }); return m; }
    getLastColumn() { let m = 0; this.d.forEach(row => row.forEach((x, j) => { if (x !== '') m = Math.max(m, j + 1); })); return m; }
    getMaxRows() { return 1000; }
    getRange(r, c, nr = 1, nc = 1) { return new Range(this, r, c, nr, nc); }
    getDataRange() { return new Range(this, 1, 1, Math.max(1, this.getLastRow()), Math.max(1, this.getLastColumn())); }
    setFrozenRows() {} autoResizeColumns() {}
  }
  const ss = { getUrl: () => 'https://docs.google.com/spreadsheets/d/GIA/edit', getSheetByName: n => sheets[n] || null, insertSheet: n => (sheets[n] = new Sheet(n)) };
  const cache = {};
  const ctx = vm.createContext({
    console, JSON, Math, Date, String, Number, Array, Object, Set, Map, RegExp, parseInt, parseFloat, isNaN,
    SpreadsheetApp: { getActiveSpreadsheet: () => ss },
    ContentService: { MimeType: { JSON: 'json' }, createTextOutput: t => ({ t, setMimeType() { return this; }, getContent() { return this.t; } }) },
    LockService: { getScriptLock: () => ({ waitLock() {}, releaseLock() {} }) },
    CacheService: { getScriptCache: () => ({ get: k => cache[k] || null, put: (k, v) => { cache[k] = v; }, remove: k => { delete cache[k]; } }) },
    Utilities: { formatDate: (d, tz, f) => { const t = new Date(d.getTime() + 7 * 36e5), p = n => String(n).padStart(2, '0'); return t.getUTCFullYear() + '-' + p(t.getUTCMonth() + 1) + '-' + p(t.getUTCDate()); } },
    Logger: { log() {} }, DriveApp: { getFolderById() { throw new Error('không có Drive trong bản thử'); } },
  });
  vm.runInContext(fs.readFileSync(codePath, 'utf8'), ctx, { filename: 'Code.gs' });
  const call = (fn, arg) => vm.runInContext(fn + '(' + (arg ? 'JSON.parse(' + JSON.stringify(JSON.stringify(arg)) + ')' : '') + ')', ctx);
  return {
    sheets, ctx,
    setup() { call('caiDat'); call('caiDatQuanTri'); },
    post(body) { return JSON.parse(call('doPost', { postData: { contents: body } }).getContent()); },
    get(params) { return JSON.parse(call('doGet', { parameter: params }).getContent()); },
    rows(name) { const s = sheets[name]; if (!s) return []; const h = s.d[0]; return s.d.slice(1).filter(r => r.some(x => x !== '')).map(r => Object.fromEntries(h.map((k, j) => [k, r[j] === undefined ? '' : r[j]]))); },
    setCell(name, keyCol, keyVal, col, val) { const s = sheets[name], h = s.d[0], kc = h.indexOf(keyCol), cc = h.indexOf(col); for (let i = 1; i < s.d.length; i++) if (String(s.d[i][kc]) === String(keyVal)) { s.put(i + 1, cc + 1, val); return true; } return false; },
  };
}
module.exports = { makeServer };
