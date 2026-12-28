#!/usr/bin/env python3
"""Dựng day-online/bai/bNN.js từ bản soạn gọn (cong-cu/day-online/soan/*.py) và bộ đồ nghề của web 120 ngày (bo_do.js).
   python3 cong-cu/day-online/soan.py <bodo.json> [số buổi…]
Bản soạn: B(số, "Title|标题", ...). Chuỗi "Anh|Trung@tranh"; phần nào thiếu tiếng Trung hoặc tranh thì tự tra thẻ từ. Buổi 3–6 soạn tay, không đụng tới."""
import json, os, re, sys, glob, hashlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KHO = json.load(open(sys.argv[1])); D = KHO['B']; THE = KHO['THE']; CHI = set(map(int, sys.argv[2:]))
cjk = lambda s: bool(re.search('[\u4e00-\u9fff]', s)); ch = lambda t: re.sub(r"[.!?]", '', t.lower().replace('’', "'")).strip()
co = lambda p: os.path.exists(f'tai-nguyen/{p}.webp'); LOI = []
from importlib import util as _u
sp = _u.spec_from_file_location('tubo', 'cong-cu/day-online/soan/tu_bo_sung.py'); tb = _u.module_from_spec(sp); sp.loader.exec_module(tb)
TEN = {'Leo': 'leo', 'Anna': 'anna', 'Bông': 'bong', 'Xiaomei': 'xiaomei'}
def tra(w):
    k = ch(w); c = dict(THE.get(k) or {}); t = tb.TU.get(k)
    if t: c['zh'] = t[0] or c.get('zh', ''); c['img'] = t[1] if len(t) > 1 and t[1] else c.get('img', '')
    if not c.get('img'):
        f = re.sub(r'[^a-z0-9]+', '_', k).strip('_')
        for p in (f'cp/tu/{f}', f'tranh/{f}'):
            if co(p): c['img'] = p; break
    if c.get('img') and not co(c['img']): c['img'] = ''
    if k in tb.TAT: c['img'] = tb.TAT[k]
    return c
def P(s, tu=False, anh=False):
    """'en|zh@img' → {en,zh,img}. tu: tự tra nghĩa của từ đơn; anh: tự tra tranh"""
    if isinstance(s, dict): return s
    img = ''
    if '@' in s: s, img = s.rsplit('@', 1)
    o = {'en': '', 'zh': ''}
    H = [x.strip() for x in s.split('|')]
    if len(H) == 2 and cjk(H[0]) and cjk(H[1]) and re.search('[a-z]{2}', H[0]): o['en'], o['zh'] = H   # tiếng Anh có chêm chữ Hán
    else:
        for x in H:
            if x: o['zh' if cjk(x) else 'en'] = x
    if o['en'] in TEN and tu: img = img or f"nhan-vat/kids_{TEN[o['en']]}_a"
    c = tra(o['en']) if (tu or anh) and o['en'] else {}
    if tu and not o['zh'] and '|' not in s: o['zh'] = c.get('zh', '')
    if anh and not img: img = c.get('img', '')
    if img:
        if '/' not in img: img = tb.TAT.get(img) or ('cp/tu/' + img if co('cp/tu/' + img) else 'tranh/' + img if co('tranh/' + img) else tra(img.replace('_', ' ')).get('img') or 'tranh/' + img)
        if not co(img): LOI.append(f'thiếu tranh {img} ({s})')
        o['img'] = img
    return {k: v for k, v in o.items() if v or k != 'img'}
Hh = lambda e, z: {'en': e, 'zh': z}
def xao(L, k):
    n = len(L); h = int(hashlib.md5(k.encode()).hexdigest(), 16); I = list(range(n))
    for i in range(n - 1, 0, -1): h, r = divmod(h, i + 1); I[i], I[r] = I[r], I[i]
    if I == list(range(n)): I = I[1:] + I[:1]
    return [L[i] for i in I]
NET = tb.CHU
# ---------- tranh truyện ghép ----------
BO = set(tb.BO_TRANH); KHOA = sorted((k for k in set(THE) | set(tb.TU) if k not in BO and len(k) > 2), key=len, reverse=True)
ZHT = {}
for k in KHOA:
    c = tra(k)
    if c.get('zh') and c.get('img'): ZHT.setdefault(c['zh'], k)
ZK = sorted((z for z in ZHT if len(z) > 1 or z in tb.ZH1), key=len, reverse=True)
def vat(t, zh):
    r = []; s = t if zh else ' ' + re.sub(r"[^a-z' ]+", ' ', t.lower().replace('’', "'")) + ' '
    if zh:
        for z in ZK:
            if z in s and tra(ZHT[z])['img'] not in [x[1] for x in r]: r.append((s.index(z), tra(ZHT[z])['img'])); s = s.replace(z, '＿' * len(z))
    else:
        for k in KHOA:
            for f in (k, k + 's', k + 'es'):
                i = s.find(' ' + f + ' ')
                if i >= 0:
                    m = tra(k).get('img')
                    if m and m not in [x[1] for x in r]: r.append((i, m))
                    s = s.replace(' ' + f + ' ', ' ' + '＿' * len(f) + ' '); break
    return [m for _, m in sorted(r)][:3]
def nguoi(x, t):
    r = [tb.VAI[x['who']][0]] if x.get('who') in tb.VAI else []
    for n, k in TEN.items():
        p = f'nhan-vat/kids_{k}_a'
        if n in t and p not in r: r.append(p)
    for k, p in tb.NGUOI.items():
        if re.search(k, t) and p not in r: r.append(p)
    return r[:2]
def truyen(T, sua):
    o = {}
    for L, l in ((T['E'], 'en'), (T['Z'], 'zh')):
        R = []
        for j, x in enumerate(L):
            t = x[l]; y = {l: t}
            if x.get('who') in tb.VAI: y['who'] = tb.VAI[x['who']][1]
            if 'canh/' in x['img'] and co(x['img']): y['img'] = x['img']   # tranh cảnh vẽ thật (cong-cu/tranh-truyen); chưa có thì ghép
            else:
                v = sua.get(f"{'E' if l == 'en' else 'Z'}{j}"); v = [P('x@' + m)['img'] for m in v.split(',') if m] if v is not None else vat(t, l == 'zh'); nn = sua.get(f"n{'E' if l == 'en' else 'Z'}{j}"); y['gh'] = {'nv': nguoi(x, t) if nn is None else [f'nhan-vat/{q}_a' for q in nn.split(',') if q], 'vat': v}
                for q in y['gh']['nv']:
                    if not co(q): LOI.append(f'thiếu nhân vật {q}')
                if not y['gh']['nv'] and not v and nn is None: y['gh']['nv'] = ['cp/nhan-vat/thay_nam_a']
            R.append(y)
        o['E' if l == 'en' else 'Z'] = R
    return o
# ---------- các trang ----------
SONG1 = [[('🙌', 'Do the actions with me.|跟我一起做动作。'), ('🎤', 'Sing the last word.|唱最后一个词。')], [('👏', 'Clap with the music.|跟音乐拍手。'), ('🎤', 'Sing with me!|我们一起唱！')], [('🕺', 'Stand up and dance.|站起来，跳舞。'), ('🎤', 'Sing the last word.|唱最后一个词。')]]
SONG2 = [[('👏', 'You hear a word we know? Clap!|听见学过的词，就拍手！')], [('✏️', 'Draw one thing you hear.|听一听，画一画。')], [('🖐', 'How many words do you know? Count!|你听懂几个词？数一数！')]]
DAU_N = {"lam": ["Hai đội: Mặt Trời và Mặt Trăng. Bấm tên đội để đổi chỗ các con.", "Một đội chọn ô, nhưng CẢ HAI đội cùng làm: viết hoặc nghĩ 10 giây, cô đếm “One, two, three!” rồi cả lớp giơ giấy hoặc nói.", "Đội nào có đủ các con trả lời đúng thì cô bấm + cho đội đó. Cả hai đội cùng đúng thì cùng được sao.", "Bấm tiếp: mở đáp án, bấm lần nữa: về bảng ô."], "noi": ["Which number? Go, team!", "加油！"], "nhe": "Đội được hội ý một lần, cô mở câu dễ (1 sao).", "kho": "Con đặt câu hỏi cho đội bạn."}
HIEU_N = {"lam": ["Cô đọc câu hỏi, đếm “One, two, three!”, cả lớp giơ số cùng lúc. Bấm tiếp: hiện đáp án, tranh và câu trong truyện.", "Đây không phải bài kiểm tra trí nhớ: con nào chưa chắc thì cô bấm “Look back” cho xem lại câu đó.", "Câu hỏi tiếng này, con được trả lời bằng tiếng kia. Mỗi câu mời một con nói cả câu."], "noi": ["How do you know?", "你怎么知道？"], "nhe": "Con chỉ giơ số, bạn bên cạnh nói hộ câu.", "kho": "Con đặt thêm một câu hỏi về truyện cho cả lớp."}
DICH_N = {"lam": ["Leo chỉ hiểu tiếng Anh, Xiaomei chỉ hiểu tiếng Trung. Con ở giữa nói lại cho bạn kia hiểu.", "Cô đóng Leo hoặc Xiaomei, làm mặt “không hiểu” nếu con nói nhầm tiếng.", "Con nói ý trước, bấm tiếp mới mở câu mẫu. Nói khác câu mẫu mà đúng ý vẫn khen.", "Câu cuối có ngôi sao là thử thách cho con nói tốt; con khác nói một ý."], "noi": ["Xiaomei doesn’t understand. Can you help?", "帮帮Leo！"], "nhe": "Hai con cùng dịch, mỗi con nửa câu."}
KIEU = [{"ic": "😴", "en": "sleepy", "zh": "很困"}, {"ic": "😡", "en": "angry", "zh": "很生气"}, {"ic": "🤖", "en": "robot", "zh": "机器人"}, {"ic": "🤫", "en": "quiet", "zh": "小声"}, {"ic": "😆", "en": "happy", "zh": "很开心"}]
def nhom(F, them, bo):
    def L(ds, zs):
        R = []; seen = set()
        for x in ds:
            w = re.sub(r'^[^:]*:\s*', '', x['en']) if ':' in x['en'] else x['en']
            if ch(w) in bo or ch(w) in seen or not w: continue
            seen.add(ch(w)); c = tra(w); o = {'en': w, 'zh': c.get('zh') or x.get('zh') or ''}
            if ch(w) in tb.DAC: o.update(tb.DAC[ch(w)])
            elif c.get('img') or co(x.get('img') or '-'): o['img'] = c.get('img') or x['img']
            else: o['ic'] = tb.IC.get(ch(w), '💬')
            if ch(w) in tb.VD: o['vd'] = P(tb.VD[ch(w)])
            R.append(o)
        return R
    moi = [({**P(x, 1, 1), **tb.DAC[ch(P(x)['en'])]} if ch(P(x)['en']) in tb.DAC else P(x, 1, 1)) for x in them] + L(F['moi'], F['moiZ']); on = L(F['on'], F['onZ']); m = {ch(x['en']) for x in moi}; on = [x for x in on if ch(x['en']) not in m]
    for x in moi:
        if ch(x['en']) in tb.VD and 'vd' not in x: x['vd'] = P(tb.VD[ch(x['en'])])
    return moi, on
def B(b, ten, tim, ask, fr, mau, cau, them=(), chon=(), xep=(), di=None, san=None, tro=None, noi=None, look=None, hoi=(), T=1, dich=(), kho=None, ra=None, dien=None, chu=None, tu=(), bo=(), tranh=None, anhbia=None, mt=(), biet=(), nh='', show=None, nhin=None, mausua=None, hat=None, hieudan=None, cs=None):
    if CHI and b not in CHI: return
    o = D[str(b)]; C = o['cap']; cp = lambda x: ({'en': C[x][0], 'zh': C[x][1]} if isinstance(x, int) else P(x)); t = P(ten); S = []; n = b
    def cap2(x):
        if isinstance(x, tuple): r = cp(x[0]); r['img'] = P('x@' + x[1])['img']; return r
        return cp(x)
    M = [cap2(x) for x in mau]
    for m in M:
        if 'img' not in m:
            v = vat(m['en'], 0) or vat(m['zh'], 1); m['img'] = v[0] if v else 'cp/nhan-vat/thay_nam_a'
    moi, on = nhom(o['flash'], tu, {ch(x) for x in bo}); allw = [x for x in moi + on if x.get('zh') and x.get('img') and ch(x['en']) not in tb.TRUU]
    # từ nào của buổi chưa nằm trong thẻ hoặc cụm nào thì thêm vào cuối: trang từ vựng phải đủ mọi từ
    co_ = lambda w: any(re.search(r'(^|[^a-z])' + re.escape(w) + r"(s|es)?($|[^a-z])", ch(x['en'])) for x in moi + on)
    m2, o2 = nhom(o['flash'], (), set()); them_m = [x for x in m2 if not co_(ch(x['en']))]; moi = moi + them_m; on = on + [x for x in o2 if not co_(ch(x['en']))]
    for x in moi + on:
        if not x.get('zh'): LOI.append(f"{b}: chưa có tiếng Trung: {x['en']}")
        if x.get('ic') == '💬' and 'vd' not in x: LOI.append(f"{b}: chưa có tranh lẫn câu mẫu: {x['en']}")
    if not moi: moi, on = [], on
    sach = lambda L: [v for v in L if v['yt'] and 'Góc Luyện' not in v['ten']]
    V = [dict(l=l, ten=n_, yt=y) for l, n_, y in tb.HAT.get(b, ())] + sach(o['video'])
    for j in sorted((x for x in range(max(3, b - 5), min(56, b + 5) + 1) if x != b), key=lambda x: (D[str(x)]['u'] != o['u'], abs(x - b))):
        if {'en', 'zh'} <= {v['l'] for v in V}: break
        V += [v for v in sach(D[str(j)]['video']) if v['l'] not in {w['l'] for w in V}][:1]
    ve = [v for v in V if v['l'] == 'en'] or V; vz = [v for v in V if v['l'] == 'zh' and v['yt'] != ve[0]['yt']] or [v for v in V if v['yt'] != ve[0]['yt']] or V
    TR = o['truyen'][T if T < len(o['truyen']) else 0]; ref = f'S{b}'; tt = Hh(TR['en'] or t['en'], TR['zh'] or t['zh'])
    if tranh and 'ten' in tranh: tt = P(tranh['ten'])
    if TR['Z'] and re.search('[—-]$', TR['Z'][0]['zh']): TR = {**TR, 'Z': TR['Z'][1:]}; hoi = [(q, op, i, None if z is None else z - 1) for q, op, i, z in hoi]
    truy = truyen(TR, tranh or {})
    anhbia = anhbia or tb.BIA.get(b); bia = anhbia and P('x@' + anhbia)['img'] or (allw[0]['img'] if allw else M[0]['img'])
    a = lambda **k: S.append(k)
    # 0 hát
    a(t='cover', p=0, min=0, vai='co', how='find', img=bia, h=t, q=P(tim), n={'lam': ['Đón từng con vào phòng, gọi tên.', 'Con đi tìm đồ vật thật trong nhà rồi giơ lên. Mỗi con nói một từ về món đồ của mình.'], 'noi': ['Show me!', '给我看！']})
    g = lambda L: [{'ic': i, **P(x)} for i, x in L]
    a(t='song', p=0, min=3, vai='con', how='stand', yt=ve[0]['yt'], l=ve[0]['l'], ten=ve[0]['ten'], h=Hh('Sing with me!', '我们一起唱！'), viec=g(SONG1[n % 3]), n={'lam': ['Con đứng dậy hát và làm động tác. Cô hát cùng, quay mặt vào camera.', 'Lượt 2 (nếu còn giờ): cô tắt tiếng ở một câu để các con hát tiếp.'], 'nhe': 'Con chỉ làm động tác, hát từ cuối câu.'})
    a(t='song', p=0, min=3, vai='co', how='listen', yt=vz[0]['yt'], l=vz[0]['l'], ten=vz[0]['ten'], h=Hh('Watch and listen', '看一看，听一听'), viec=g(SONG2[n % 3]), n={'lam': ['Giao việc nghe TRƯỚC khi bấm phát. Dừng video 1–2 lần để hỏi, không xem một mạch.', 'Xem xong, hai con nói điều mình nghe được, các bạn giơ ngón cái nếu đồng ý.'], 'noi': ['What did you hear?', '你听见了什么？']})
    if n % 3: sh = show or (['day'] if n % 2 else ['month']); a(t='today', p=0, min=1, vai='co', how='say', show=sh, h=Hh('Today', '今天'), n={'lam': ['Hỏi thật về hôm nay. Cả lớp nói, rồi 2–3 con nói riêng.', 'Bấm tiếp để hiện câu mẫu.']})
    else: a(t='mood', p=0, min=1, vai='co', how='fingers', h=Hh('How are you today?', '你今天怎么样？'), n={'lam': ['Các con giơ ngón tay cùng lúc: 1, 2, 3 hoặc 4.', 'Chọn hai con khác số, hỏi thêm bằng câu của cô.']})
    # 1 từ
    N = []
    if moi:
        for i in range(0, len(moi), 10 if len(moi) != 11 else 11): N.append({'h': Hh('New words', '新词'), 'items': moi[i:i + (10 if len(moi) != 11 else 11)]})
    k = 10
    for i in range(0, len(on), k): N.append({'h': Hh('Words we know', '学过的词'), 'on': 1, 'items': on[i:i + k]})
    if not N: LOI.append(f'{b}: không có từ')
    a(t='tv', p=1, min=3 if dien else 4, vai='co', how='say', h=Hh('Words for today', '今天的词语'), nhom=N, n={'lam': ['Bấm tiếp: hiện tranh, cả lớp nói tiếng nào nhớ được. Bấm lần nữa: hiện chữ, cả lớp nói lại cả hai tiếng.', 'Con đã học các từ này trên web nên cô đi nhanh, chỉ dừng ở từ con ngập ngừng.', 'Từ nào không cần, cô bấm “Chọn từ” để ẩn trước giờ học. Bấm vào một thẻ trong bảng để phóng to.'], 'noi': ['What is it?', '这个用中文怎么说？'], 'nhe': 'Con chỉ nói một tiếng, bạn khác nói tiếng kia.', 'kho': 'Con đặt một câu ngắn với từ vừa nói.'})
    W = []; dung_ = set()
    for x in allw:
        if x['img'] not in dung_ and x['zh'] not in dung_: W.append(x); dung_ |= {x['img'], x['zh']}
    R = xao(W, f'w{b}') if len(W) > 1 else W; g3 = lambda x: {k: x[k] for k in ('img', 'en', 'zh')}
    if len(R) >= 6:
        lat = dict(t='lat', p=1, min=2, vai='co', how='say', h=Hh('Can you guess?', '猜一猜！'), items=[g3(x) for x in R[:4]], n={'lam': ['Mỗi từ ba nhịp: hé 2 ô, hé 5 ô, mở hết. Con đoán ngay từ nhịp đầu, đoán sai càng vui.', 'Con đoán bằng tiếng này thì bạn khác nói lại bằng tiếng kia.'], 'noi': ['Is it a…?', '是不是……？']})
        mis = dict(t='missing', p=1, min=2, vai='co', how='write', h=Hh("What's missing?", '什么不见了？'), items=[g3(x) for x in R[-6:]], order=[(n + 1) % 6, (n + 4) % 6], n={'lam': ['Cho con nhìn 10 giây, nhắm mắt, bấm tiếp: một tranh biến mất.', 'Con vẽ hoặc viết ra giấy, giơ lên cùng lúc, rồi cả lớp nói cả hai tiếng.']})
        qs = []
        for i in range(3):
            d = R[i % len(R)]; k2 = [x for x in R if x is not d][i:i + 2]; op = xao([d] + k2, f'n{b}{i}'); qs.append({'q': {'zh': d['zh']} if i % 2 == 0 else {'en': d['en']}, 'o': [{'img': x['img']} for x in op], 'a': [op.index(d)]})
        ngh = dict(t='pick', p=1, min=2, vai='co', how='fingers', h=Hh('Which picture?', '哪张图？'), qs=qs, n={'lam': ['Cô đọc từ, đếm “One, two, three!”, cả lớp giơ số cùng lúc.', 'Mở đáp án rồi cả lớp nói từ đó bằng tiếng kia.'], 'noi': ['Number one, two or three?']})
        G = [[lat, mis], [ngh, lat], [mis, ngh]][n % 3]
        if dien: G = [mis if n % 2 else lat]; G[0]['min'] = 4
        S += G
    # 2 mẫu câu
    a(t='mau', p=2, min=4, vai='co', how='say', h=Hh('Ask and answer', '问一问，答一答'), ask=P(ask), fr=P(fr), items=[{'img': m['img'], 'en': m['en'], 'zh': m['zh']} for m in M], n={'lam': ['Cô hỏi, cả lớp đáp; rồi nửa lớp hỏi, nửa lớp đáp; rồi con hỏi con.', 'Mỗi thẻ: con nói câu trước, cô bấm tiếp cho hiện câu mẫu để đối chiếu.', 'Đi hết lượt tiếng Anh rồi mới sang tiếng Trung.'], 'nhe': 'Con chỉ nói từ thay vào ô trống.', 'kho': 'Con tự nghĩ từ mới để thay vào.'})
    if cau:
        l, r = [x.strip() for x in cau.split('=')]; f = lambda s: [(m[0].strip(), int(m[1])) for m in re.findall(r'(.+?)/(\d)\s*', s)]; e, z = f(l), f(r)
        full = {'en': ' '.join(x for x, _ in e), 'zh': ''.join(x for x, _ in z)}
        ex = cs or ''
        a(t='bridge', p=2, min=3, vai='co', how='look', h=Hh('Same or different?', '什么一样？什么不一样？'), en=e, zh=z, full=full, more=[{k: v for k, v in cp(x).items() if k != 'img'} for x in them], n={'lam': ['Để con tìm trước 20 giây: phần nào giống, phần nào đổi chỗ, phần nào chỉ có ở một tiếng?', 'Bấm tiếp để tô màu các phần cùng nghĩa.'] + ([f'Chốt: {ex}'] if ex else []), 'nhe': 'Cô chỉ một chữ tiếng Anh, con chỉ chữ cùng nghĩa.', 'kho': 'Con đổi một từ rồi nói cả hai câu.'})
    # 3 bài tập
    def lc(s): 
        L = [x.strip() for x in s.split(';')]; return [P(x.lstrip('*'), 1) for x in L], [i for i, x in enumerate(L) if x.startswith('*')]
    qs = []
    for q, op in chon:
        x, r = lc(op); assert r, (b, q); qs.append({'q': P(q), 'o': [{k: v for k, v in y.items() if v} for y in x], 'a': r})
    if qs: a(t='pick', p=3, min=1 if (chu or noi or 'tô' in o['nhan'] or 'chép' in o['nhan']) else 2, vai='co', how='fingers', h=Hh('Which one is right?', '哪个对？'), qs=qs, n={'lam': ['Con giơ số cùng lúc. Hỏi một con chọn khác: vì sao con chọn số đó?', 'Câu nào nhiều con nhầm thì cô cho con nói lại cả câu đúng.'], 'noi': ['Tell me why.']})
    I = []
    for s in xep:
        w = s.split('|')
        if cjk(s): I.append({'zh': ''.join(w), 'wz': xao(w, s)})
        else: I.append({'en': ' '.join(w), 'w': xao(w, s)})
    if I: a(t='xep', p=3, min=2, vai='co', how='write', h=Hh('Put the words in order', '排一排'), items=I, n={'lam': ['Con viết thứ tự số ra giấy (ví dụ 3 1 2) rồi giơ lên cùng lúc.', 'Mời một con đọc cả câu, rồi bấm tiếp để mở đáp án.'], 'noi': ['Show me your numbers!'], 'nhe': 'Cô cho biết từ đứng đầu.'})
    if di:
        hd, l, r, it = di; (li, lt), (ri, rt) = l, r; L = []
        for s in it.split(';'): s = s.strip(); L.append({**{k: v for k, v in P(s[2:]).items() if v}, 'a': s[0]})
        a(t='move', p=3, min=2, vai='co', how='stand', h=P(hd), l={'ic': li, **P(lt)}, r={'ic': ri, **P(rt)}, items=L, n={'lam': ['Cô làm cùng con, càng vui càng tốt. Đây là nhịp vận động giữa giờ.', 'Đọc lẫn hai tiếng, đổi tốc độ, thỉnh thoảng đọc lại từ vừa rồi để đánh lừa.'], 'noi': ['Freeze!'], 'kho': 'Một con lên đọc, cô làm cùng cả lớp.'})
    c = chu or (re.findall(r'tô ([\u4e00-\u9fff])', o['nhan']) or re.findall(r'chép ([\u4e00-\u9fff])', o['nhan']) or [''])[0]
    if c:
        ic, ex, ws = NET[c]; a(t='write', p=3, min=3, vai='co', how='write', ch=c, pic=ic, h=P(ex[0]), words=[P(x) for x in ws], sec=90, n={'lam': [ex[1], 'Viết lên không trung cùng cô, đọc to số nét.', 'Con viết ba chữ ra giấy, chọn chữ đẹp nhất giơ lên camera. Cô khen đúng một điểm cụ thể của từng con.'], 'noi': ['Show me your best one!', '给我看！'], 'nhe': 'Con tô trong sách bài tập trước.', 'kho': 'Viết một từ có chữ này.'})
    elif noi: 
        a(t='talk', p=3, min=3, vai='co', how='say', h=Hh('Look at the picture', '看图说一说') if len(noi) > 1 and noi[0].startswith('@') else Hh('Talk show!', '聊一聊！'), img=P('x' + noi[0])['img'] if noi[0].startswith('@') else 'canh/u1/w_kids_c', cards=[P(x) for x in noi if not x.startswith('@')], n={'lam': ['Luyện nói Starters: con chọn số, cô đọc câu hỏi, con trả lời 1–3 từ là đạt.', 'Từ con thứ ba, để con hỏi bạn.'], 'noi': ['Can you ask your friend?'], 'nhe': 'Cô cho hai lựa chọn: Is it red or blue?', 'kho': 'Con trả lời cả câu và hỏi lại bạn.'}); noi = None
    # 4 nói
    if san: a(t='stage', p=4, min=2, vai='co', how='say', h=P(san[0]), sample=[P('x@' + x)['img'] for x in san[1].split(',')], n={'lam': ['SÂN CỦA CÔ. ' + san[2], 'Bấm ô ảnh để thay bằng ảnh thật của cô.']})
    if tro:
        ic, h, L, lam = tro[:4]; bank = tro[4] if len(tro) > 4 else ''
        x = dict(t='game', p=4, min=6, vai='con', how='talk', ic=ic, h=P(h), lines=[{'ic': i, **P(s)} for i, s in L], sec=60, n={'lam': lam, 'nhe': 'Con làm cùng một bạn, chỉ nói một từ.', 'kho': 'Con làm người dẫn trò thay cô.'})
        if bank: x['bank'] = [P(w, 1, 1) for w in bank.split(';')]
        S.append(x)
    if noi: a(t='talk', p=4, min=4, vai='con', how='talk', h=Hh('Talk show!', '聊一聊！'), img=P('x' + noi[0])['img'] if noi[0].startswith('@') else 'canh/u1/w_kids_c', cards=[P(x) for x in noi if not x.startswith('@')], n={'lam': ['Luyện nói Starters. Hai con đầu cô hỏi, từ con thứ ba thì con hỏi con.', 'Trả lời 1–3 từ là đạt.'], 'kho': 'Con trả lời cả câu và hỏi lại bạn.'}, du=1)
    # 5 thi đấu
    A2 = [x for x in R if len(x['en']) < 22]; E = []; se, sz, st = Hh('Say it in Chinese.', '用中文说。'), Hh('Say it in English.', '用英语说。'), Hh('Say it in two languages.', '用两种语言说。')
    if len(A2) >= 5:
        w = A2[1:]; E += [dict(l=se, d=1, q={'en': w[0]['en']}, a={'zh': w[0]['zh']}), dict(l=sz, d=1, q={'zh': w[1]['zh']}, a={'en': w[1]['en']}), dict(l=st, d=1, q={'img': w[2]['img']}, a={'en': w[2]['en'], 'zh': w[2]['zh']})]
        E += [dict(l=se, d=2, q={'en': M[0]['en']}, a={'zh': M[0]['zh']}), {'may': 1, 'd': 1}, dict(l=sz, d=2, q={'zh': M[-1]['zh']}, a={'en': M[-1]['en']}), dict(l=Hh('Answer the question.', '回答问题。'), d=2, q={k: v for k, v in P(ask).items() if k == ('zh' if n % 2 else 'en')} or P(ask), a={'en': M[1]['en'], 'zh': M[1]['zh']}), dict(l=st, d=1, q={'img': w[3]['img']}, a={'en': w[3]['en'], 'zh': w[3]['zh']})]
        x = P(cau and '' or '') ; m = M[2 % len(M)]; E.append(dict(l=Hh('Act it out!', '演一演！'), d=1, q={'en': A2[0]['en'], 'zh': A2[0]['zh']}, a={'img': A2[0]['img'], 'en': A2[0]['en'], 'zh': A2[0]['zh']}))
    else: LOI.append(f'{b}: thiếu từ cho thi đấu ({len(A2)})')
    a(t='dau', p=5, min=6, vai='con', how='write', h=Hh('Team challenge!', '比一比！'), o=E, n=DAU_N)
    # 6 đọc
    sc = truy['E']; LK = P(look or 'Who can you see? What are they doing?|你看见了谁？他们在做什么？')
    pic = lambda x: {k: x[k] for k in ('img', 'gh') if k in x}
    if not dien: a(t='story', p=6, min=1, vai='co', how='say', mode='look', h=tt, q=LK, sc=[pic(sc[0]), pic(sc[-1])] if len(sc) > 1 else [pic(sc[0])], n={'lam': ['Con đã nghe truyện này trên web. Che lời, con nhìn tranh và nhớ lại chuyện gì xảy ra.', 'Nhận mọi câu trả lời, kể cả một từ.'], 'noi': ['Why? Tell me more.']})
    a(t='story', p=6, min=1 if dien else 2, vai='co', how='say', mode='en', h=tt, ref=ref, n={'lam': ['Lượt tiếng Anh. Con đã quen truyện nên đọc cùng cô, không chỉ ngồi nghe: cô dừng trước chữ cuối, con nói tiếp.', 'Mỗi tranh mời một con đọc lại, các bạn làm động tác theo lời.'], 'noi': ['Read with me!'], 'nhe': 'Con chỉ nói chữ cuối câu.', 'kho': 'Con đọc cả tranh một mình, có diễn cảm.'})
    a(t='story', p=6, min=1 if dien else 2, vai='co', how='listen', mode='zh', h=tt, ref=ref, n={'lam': ['Lượt tiếng Trung. Bấm loa cho nghe mẫu từng tranh, cả lớp đọc theo.', 'Con giơ ngón cái khi nghe thấy một từ của buổi hôm nay.'], 'noi': ['请听！', '跟我读！'], 'nhe': 'Con chỉ đọc theo một cụm ngắn.'})
    H = []
    for q, op, ce, cz in hoi:
        x, r = lc(op); assert len(r) == 1, (b, q, op); assert ce is None or ce < len(truy['E']), (b, q, 'E'); assert cz is None or cz < len(truy['Z']), (b, q, 'Z', len(truy['Z']))
        H.append({'q': {k: v for k, v in P(q).items() if v}, 'o': x, 'a': r[0], 'c': [-1 if ce is None else ce, -1 if cz is None else cz]})
    if len(H) != 5: LOI.append(f'{b}: {len(H)} câu hỏi truyện')
    a(t='hieu', p=6, min=3, vai='con', how='fingers', ref=ref, h=Hh('Five questions', '五个问题'), qs=H, n=HIEU_N)
    if dien: a(t='cast', p=6, min=4, vai='con', how='talk', h=Hh('Lights, camera, action!', '开始表演！'), ref=ref, roles=[{'img': tb.VAI[x][0], 'n': tb.VAI[x][1]} for x in dien.split(',')], styles=KIEU, n={'lam': ['Bấm vào vai để giao cho một con. Bấm một kiểu diễn; mỗi nhóm một kiểu khác nhau.', 'Nhóm 1 tiếng Anh, nhóm 2 tiếng Trung. Con ngồi xem làm đạo diễn: hô “Action!” và “Cut!”.', 'Lớp từ 6 con: chia phòng nhỏ tập 3 phút.'], 'noi': ['Quiet, please… Action!'], 'nhe': 'Cô đứng sau nhắc lời, con làm động tác.', 'kho': 'Con thêm một câu kết của riêng nhóm.'})
    else: a(t='story', p=6, min=2, vai='con', how='say', mode='dub', h=Hh('You tell the story!', '你来讲故事！'), ref=ref, n={'lam': ['Chữ đã ẩn. Mỗi con lồng tiếng một tranh, tự chọn tiếng Anh hay tiếng Trung.', 'Bấm P nếu con cần nhìn chữ gợi ý.'], 'noi': ['Your voice, please!'], 'kho': 'Thêm một câu không có trong truyện.'}, du=1)
    # 7 chuyển ngữ
    I = [{'f': 'zh' if i == 1 else 'en', **{k: v for k, v in cp(x).items() if k != 'img'}} for i, x in enumerate(dich)]
    if kho is None:
        m = re.search(r'\[Bản nâng cao\].*?["“](.+?)["”].*?Mẫu:\s*(.+)$', o['lop']['slideZ']); 
        if m: kho = m[1].replace(' – ', ', ') + '|' + re.sub(r'\s*\([A-ZĀ-ſ][^\u4e00-\u9fff]*\)?\s*$', '', m[2]).split(' (')[0].strip()
    if kho: I.append({'f': 'en', 'kho': 1, **P(kho)})
    a(t='dich', p=7, min=5, vai='con', how='say', h=Hh('Little interpreter', '小翻译'), items=I, n=DICH_N)
    # 8 tạm biệt
    if biet: a(t='cando', p=8, min=1, vai='con', how='fingers', h=Hh('What can you do now?', '你现在会什么？'), items=[P(x) for x in biet], n={'lam': ['Mỗi dòng con tự chấm: 1 ngón đang tập, 2 ngón gần được, 3 ngón làm được.', 'Cô ghi lại con nào giơ 1 để ôn đầu buổi sau.']})
    q, f = ra; a(t='exit', p=8, min=1 if biet else 2, vai='con', how='say', h=P(q), fr=[P(f)], n={'lam': ['Mỗi con nói một câu để “ra cửa”. Bấm tên con khi con nói xong.', 'Con ít nói nhất buổi này được mời trước.']})
    a(t='end', p=8, min=1, vai='co', how='look', h=Hh('See you next time!', '下次见！'), n={'lam': ['Khen mỗi con một điều cụ thể cô đã ghi lại.', 'Nhắc hai ngày web trước buổi sau.']})
    tong = sum(s['min'] for s in S if not s.get('du')); ph = {}
    for s in S:
        if not s.get('du'): ph[s['p']] = ph.get(s['p'], 0) + s['min']
    if os.environ.get('VAT'):
        for l in 'EZ':
            for j, x in enumerate(truy[l]):
                if 'gh' in x: print(f"\n  {b}{l}{j} {(x.get('en') or x.get('zh'))[:95]} → {[p.split('/')[-1].replace('kids_', '').replace('_a', '') for p in x['gh']['nv']]} {[p.split('/')[-1] for p in x['gh']['vat']]}", end='')
    if tong != 60: LOI.append(f'{b}: {tong} phút {ph}')
    dic = list(mt) or [f"Hỏi – đáp: {P(ask)['en']} · {P(ask)['zh']}", *([f'Thấy điểm khác giữa hai tiếng: {cs}'] if cs else []), *([f'Viết chữ {c}'] if c else []), f"Đọc truyện {tt['en']} và trả lời 5 câu hỏi", 'Dịch hai chiều các câu của buổi']
    J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':')); PH = ['Hát và xem', 'Từ vựng', 'Mẫu câu', 'Bài tập', 'Nói với cô và bạn', 'Thi đấu', 'Đọc sách', 'Chuyển ngữ', 'Tạm biệt']
    out = f"/* Buổi {b} · {('Unit %d' % o['u']) if o['u'] else nh} · {t['en']}. Sinh bởi cong-cu/day-online/soan.py từ cong-cu/day-online/soan/, sửa ở đó. */\n(window.BAI = window.BAI || {{}})[{b}] = {{\n u: {o['u']}, " + (f"nh: {J(nh)}, " if not o['u'] else '') + f"t: {J(t)}, web: {J(o['web'])}, sau: {J([x + 2 for x in o['web']] if b < 60 else [])},\n dich: {J(dic)},\n s: [\n"; last = -1
    for i, s in enumerate(S):
        if s['p'] != last: last = s['p']; out += f"\n  /* ===== {PH[last]} ===== */\n"
        out += '  ' + J(s) + (',' if i < len(S) - 1 else '') + '\n'
    open(f'day-online/bai/b{b:02d}.js', 'w').write(out + f" ],\n truyen: {J({ref: truy})}\n}};\n"); print(b, 'ok', end=' ')
for f in sorted(glob.glob('cong-cu/day-online/soan/u*.py')): exec(compile(open(f).read(), f, 'exec'))
print(); print('\n'.join(dict.fromkeys(LOI)))
