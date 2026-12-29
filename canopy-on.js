/* =====================================================================
   CANOPY · HỘP ÔN GẮN VỚI BÀI ĐANG HỌC (chị Duyên góp ý 29/12/2026: từ trong hộp lung tung, không khớp bài)
   - Lượt ôn 8 câu: trước hết là từ của unit đang học, ưu tiên từ có trong bài của ngày kế; tối đa 3 từ của unit trước đã đến hẹn.
   - Màn Hộp ôn xếp theo unit, unit đang học ở trên cùng.
   Nạp sau seedling-on.js, seedling-bai-moi.js.
   ===================================================================== */
(function () {
  const CU = 3, ngayCua = () => { const B = blockOf(nextDay()); return B ? B.items.filter(x => x[0] === 'day').map(x => x[1]) : []; };
  /* từ của bài ngày n: có bước Nhớ lại thì lấy đúng từ ôn + từ gọi lại của bài; bài kiểu cũ thì lấy từ có mặt trong truyện */
  const cuaBai = n => { const st = (SD.days[n] || {}).steps || [], on = st.find(x => x.type === 'on'); if (on) { const w = new Set(on.qs.map(q => q.the.en)); st.filter(x => x.type === 'goi').forEach(x => x.cards.forEach(c => w.add(c.en))); return it => w.has(it.en); }
    const s = JSON.stringify(st.filter(x => x.type === 'truyen')).toLowerCase(); return it => it.en.length > 2 && coTrong(it, s); };
  const coTrong = (it, s) => { const e = it.en.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); return (it.zh && it.zh.length > 1 && s.includes(it.zh)) || new RegExp('(?<![a-z])' + e + '(s|es)?(?![a-z])').test(s); };
  onPick = function (bank) {
    const S = onState(), t = today(), ds = new Set(ngayCua()), co = cuaBai(nextDay());
    const hop = it => (co(it) ? 0 : ds.has(it.n) ? 1 : 2), han = it => S[it.k].due <= t ? 0 : 1;
    const xep = a => shuffle(a).sort((x, y) => han(x) - han(y) || hop(x) - hop(y) || S[x.k].b - S[y.k].b);
    const nay = xep(bank.filter(it => hop(it) < 2)), cu = xep(bank.filter(it => hop(it) === 2 && !han(it))).slice(0, CU);
    let o = nay.slice(0, ON_N - cu.length).concat(cu); if (o.length < ON_N) o = o.concat(bank.filter(it => !o.includes(it) && onPic(it)).sort((x, y) => y.n - x.n)).slice(0, ON_N); return o;   /* thiếu thì lấy bài gần nhất, không bốc bừa cả khoá */
  };
  const goc = viewHop;
  viewHop = function () { goc(); const bank = onBank(), byK = {}; bank.forEach(it => { byK[it.k] = it; });
    app.querySelectorAll('.sx-ocs').forEach(khung => { const G = new Map(); [...khung.children].forEach(c => { const it = byK[c.dataset.k], B = it && blockOf(it.n), k = B ? B.key : '?'; if (!G.has(k)) G.set(k, { B, a: [] }); G.get(k).a.push(c); });
      const nay = (blockOf(nextDay()) || {}).key, ks = [...G.keys()].sort((a, b) => (b === nay) - (a === nay) || SD.map.findIndex(x => x.key === b) - SD.map.findIndex(x => x.key === a)), cau = khung.classList.contains('cau');
      const f = document.createDocumentFragment(); ks.forEach(k => { const g = G.get(k), h = document.createElement('h3'), o = document.createElement('div'); h.className = 'sx-onh'; h.innerHTML = `${cau ? 'Câu' : 'Từ'} của ${esc(g.B ? g.B.name + ' · ' + g.B.topic.split(' · ')[0] : 'bài trước')} <small>${k === nay ? 'đang học · ' : ''}${g.a.length}</small>`; o.className = khung.className; g.a.forEach(c => o.appendChild(c)); f.append(h, o); });
      const dau = khung.previousElementSibling; if (dau && dau.classList.contains('sx-onh')) dau.remove(); khung.replaceWith(f); }); };
})();
