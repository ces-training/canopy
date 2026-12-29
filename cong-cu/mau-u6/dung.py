"""Dựng bản xem thử Unit 6 (riêng, KHÔNG đụng web đang chạy). python3 dung.py <thư mục ra>
Cần: tranh trang sách (SACH_I) và mp3 cả quyển + mốc trang (SACH_A) do cong-cu/reader-bigbook sinh."""
import sys, os, re, json, base64, shutil, subprocess, hashlib
from PIL import Image
from noi_dung import *
RA = sys.argv[1]; GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); os.chdir(GOC)
SI = os.environ.get('SACH_I', '/home/claude/gui/sach/i'); SA = os.environ.get('SACH_A', '/tmp/claude-0/s/250010202848/scratchpad/giong-sach/mp3')
NET = os.environ.get('NET', '/tmp/claude-0/s/250010202848/scratchpad/hz')
sys.path.insert(0, 'cong-cu/reader-bigbook'); import dulieu
T_ = dulieu.tat()
s = open('canopy-data.js', encoding='utf8').read(); s = s[s.index('window.SD=') + 10:].strip(); D = json.JSONDecoder().raw_decode(s)[0]
AU = D['aumap']; CARD = {}; ZC = {}
for n in range(1, 121):
    for st in D['days'][str(n)]['steps']:
        if st['type'] in ('nen', 'the', 'goi'):
            for c in st['cards']:
                CARD.setdefault(c['en'], c)
                if c['zh'] and c['img'] and not c.get('plus') and n <= 56: ZC.setdefault(c['zh'], c)
for d in D['days'].values():
    for st in d['steps']:
        for c in st.get('cards', []): AU.setdefault('en:' + c['en'], c.get('a_en') or ''); AU.setdefault('zh:' + c['zh'], c.get('a_zh') or '')
        for it in st.get('items', []):
            if 'a_q' in it: AU.setdefault('zh:' + it['q'], it['a_q']); AU.setdefault('zh:' + it['a'], it['a_a'])
for w, (z, py) in DIEN.items(): CARD[w] = dict(CARD[w], zh=z, py=py, a_zh=CARD[w].get('a_zh') if CARD[w]['zh'] == z else '')
AUL = {k.lower().rstrip('!.?！。？'): v for k, v in AU.items() if v}
au = lambda l, t: AUL.get((l + ':' + t).lower().rstrip('!.?！。？'), '')
THU = 'tai-nguyen/sach' if os.environ.get('WEB') else 'mau/sach'
for w, f in TRANH.items():
    os.makedirs(f'{RA}/{THU}', exist_ok=True); shutil.copy(f'{os.path.dirname(os.path.abspath(__file__))}/tranh/{f}', f'{RA}/{THU}/the-{f}'); CARD[w] = dict(CARD[w], img=f'{THU}/the-{f}')
os.makedirs(f'{RA}/{THU}', exist_ok=True); PK = {}   # đường dẫn âm → byte
def catam(k):
    m = json.load(open(f'{SA}/{k}.json')); o = {}
    for i, (l, p, t) in enumerate(m):
        if p == 99: continue
        f = f'{THU}/{k}-{l}-{p:02}.mp3'; e = m[i + 1][2]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(max(0, t - .06)), '-to', str(max(t + .5, e - .14)), '-i', f'{SA}/{k}.mp3', '-ac', '1', '-b:a', '56k', RA + '/' + f], check=True)
        PK[f] = open(RA + '/' + f, 'rb').read(); os.remove(RA + '/' + f); o[l, p] = f
    return o
ANH, AM = {}, {}
for k in ('u6r1', 'u6r2', 'u6bb'):
    AM[k] = catam(k)
    for p in ['bia'] + list(range(1, len(T_[k]['p']) + 1)):
        f = f'{THU}/{k}-{p if p == "bia" else format(p, "02")}.webp'; im = Image.open(f'{SI}/{os.path.basename(f)[:-5]}.jpg').convert('RGB')
        im.resize((820, 820), Image.LANCZOS).save(RA + '/' + f, quality=80, method=6); ANH[k, p] = f
def trang(k, a, b):
    B = T_[k]; dau = [dict(bia=1, img=ANH[k, 'bia'], en=B['en'], zh=B['zh'], py=B['tpy'], a_en=AM[k]['en', 0], a_zh=AM[k]['zh', 0])]
    return dau + [dict(img=ANH[k, p], so=p, en=B['p'][p - 1][0], zh=B['p'][p - 1][1], py=B['py'][p - 1], a_en=AM[k]['en', p], a_zh=AM[k]['zh', p]) for p in range(a, b + 1)]
AUT = {}   # câu -> [các đoạn giọng]; câu trọn trang sách, câu lẻ cắt từ giọng sách (cat_cau.py)
for k in T_:
    if k in AM:
        for p, (e, z) in enumerate(T_[k]['p'], 1): AUL.setdefault(('en:' + e).lower().rstrip('!.?！。？'), AM[k]['en', p]); AUL.setdefault(('zh:' + z).rstrip('!.?！。？'), AM[k]['zh', p])
import cat_cau
for (l, t), f in cat_cau.lam(f'{RA}/{THU}').items():
    q = f'{THU}/{os.path.basename(f)}'; PK[q] = open(f, 'rb').read(); os.remove(f); AUL.setdefault((l + ':' + t).lower().rstrip('!.?！。？'), q)
def doan(l, t):   # trọn câu nếu có, không thì từng câu lẻ
    if au(l, t): return [dict(t=t, l=l, a=au(l, t))]
    o = []
    for x in re.findall(r'[^.!?。！？]+[.!?。！？]+', t):
        x = x.strip(); a = au(l, x); o.append(dict(t=x, l=l, a=a))
        if not a: may.append(x)
    return o
may = []
def them(n):
    o = []
    for t in THEM[n]:
        a, z = au('en', t[0]), au('zh', t[1]); may.extend(x for x, y in ((t[0], a), (t[1], z)) if not y)
        o.append(dict(imgs=[anh(w) for w in t[3]], kieu=t[4] if len(t) > 4 else '', en=t[0], zh=t[1], py=t[2], a_en=a, a_zh=z))
    return o
def the(w): c = CARD[w]; return dict(w=w, en=w, zh=c['zh'], py=c['py'], img=c['img'], a_en=c.get('a_en') or au('en', w), a_zh=c.get('a_zh') or (au('zh', c['zh']) if c['zh'] else ''))
def anh(k):   # '#u6bb-5' = trang 5 của sách, còn lại là thẻ từ
    if '/' in k: return k
    if k[0] == '#': b, p = k[1:].split('-'); return ANH[b, int(p)]
    return CARD[k]['img']
def tm(n):   # học từ rồi hỏi ngay: 2 từ một nhóm, sau đó hỏi lại bằng tiếng kia
    C = [the(w) for w in TM[n]]; N = len(C); ds = []; hoi = lambda i, L, co: dict(k='hoi', i=i, L=L, opts=[i] + [x for x in ([i + 1, i - 1, i + 2, i - 2]) if 0 <= x < co and C[x]['zh'] != C[i]['zh']][:2])
    for i in range(N):
        ds.append(dict(k='day', i=i))
        if i % 2 or i == N - 1:
            for x in ([i - 1, i] if i % 2 else [i]):
                if i + 1 >= 2: ds.append(hoi(x, 'en' if x % 2 else 'zh', i + 1))
    for x in range(N): ds.append(hoi(x, 'zh' if x % 2 else 'en', N))
    H = [d for d in ds if d['k'] == 'hoi']
    for d in H[10:]: ds.remove(d)
    assert all(c['zh'] and c['py'] for c in C), [c['w'] for c in C if not c['zh']]
    may.extend(c['w'] for c in C if not c['a_en']); may.extend(c['zh'] for c in C if not c['a_zh'])
    return dict(type='tm', cards=C, ds=ds, **(dict(lab='Từ mới trong sách', sub='Con học từ trước khi đọc') if n == 49 else dict(lab='Từ mới hôm nay', sub='Con học từ cho phần Trang thêm')))
def mau(n):
    o = []; NZ = lambda w: NHIEU_ZH.get(w) or CARD[w]['zh']
    for fe, fz, loi, V in MAU[n]:
        it = []
        for e, z, py, im, we, wz, nh in V:
            assert we in e and wz in z, (n, e, we, wz)
            it.append(dict(en=e, zh=z, py=py, img=anh(im), we=we, wz=wz, d_en=doan('en', e), d_zh=doan('zh', z), n_en=nh, n_zh=[NZ(x) for x in nh]))
        o.append(dict(fe=fe, fz=fz, loi=loi, items=it))
    return dict(type='mau', lab='Mẫu câu trong sách', sub='Con hiểu câu trước khi đọc', nhom=o)
def hieu(n, k):
    P = {t['so']: t for t in trang(k, 1, len(T_[k]['p'])) if t.get('so')}; Q = []
    for q in HIEU[n]:
        kieu, L = q[:2]; dung, nhieu = q[-2:]; t = P[dung]
        Q.append(dict(kieu=kieu, L=L, truoc=P[q[2]]['img'] if kieu == 'tiep' else '', img=t['img'], opts=[t['img']] + [P[x]['img'] for x in nhieu], cau=t[L], py=t['py'], a=t['a_' + L]))
    return dict(type='hieu', lab='Hiểu truyện', sub='5 câu hỏi về truyện vừa đọc', qs=Q)
def dap(n):
    I = []
    for L, q, qp, r, rp, im in TL[n]:
        x, y = au(L, q), au(L, r); may.extend(v for v, w in ((q, x), (r, y)) if not w); I.append(dict(L=L, q=q, py=qp, a=r, apy=rp, a_q=x, a_a=y, img=anh(im)))
    return dict(type='dap', lab='Hỏi – đáp', sub='Con nghe câu hỏi, nhìn tranh rồi trả lời', items=I)
CAU = {}   # câu Anh -> mục dịch, để xếp lại phần phiên dịch, nói theo
for d_ in range(1, 121):
    for st in D['days'][str(d_)]['steps']:
        if st['type'] in ('pdn', 'cn', 'nen', 'noi_'):
            for x in st.get('items') or [st]:
                if x.get('en') and x.get('zh') and 'py' in x and 'hangman' not in x: CAU.setdefault(x['en'], {q: x.get(q, '') for q in ('en', 'zh', 'py', 'a_en', 'a_zh')})
SANH = {}
SAN = {}   # câu của sách và của phần Mẫu câu
for k in T_:
    if k in AM and k[:2] == 'u6':
        for x in trang(k, 1, len(T_[k]['p'])):
            if x.get('so'): SAN.setdefault(x['en'], (x['zh'], x['py'])); SANH.setdefault(x['en'], x['img'])
for V in MAU.values():
    for _, _, _, I in V:
        for x in I: SAN.setdefault(x[0], (x[1], x[2]))
SAN['He is a chef!'] = ('他是厨师！', 'Tā shì chúshī!')
def cau(n, e):
    for V in THEM.values():
        for t in V:
            if t[0] == e: return dict(en=e, zh=t[1], py=t[2], a_en=au('en', e), a_zh=au('zh', t[1]))
    if e in CAU: return dict(CAU[e], py=CAU[e]['py'].replace('méi guān xi', 'Méi guānxi').replace('— ', ''))
    if e in SAN: z, p = SAN[e]; may.extend(x for l, x in (('en', e), ('zh', z)) if not au(l, x)); return dict(en=e, zh=z, py=p, a_en=au('en', e), a_zh=au('zh', z))
    for V in list(THEM.values()):
        for t in V:
            if t[0] == e: return dict(en=e, zh=t[1], py=t[2], a_en=au('en', e), a_zh=au('zh', t[1]))
    raise SystemExit(f'ngày {n}: không có câu {e}')
def noi(n):
    o = []
    for e in NOI[n]:
        c = cau(n, e)
        im = anh(NIMG[e]) if e in NIMG else SANH[e] if e in SANH else next(anh(t[3][0]) for V in THEM.values() for t in V if t[0] == e)
        for l in ('en', 'zh'): o.append(dict(img=im, say=[dict(t=c[l], l=l, w='nam', a=c['a_' + l])]))
    return dict(type='noi', turns=o)
def de(n):
    Q = []
    for i, w in enumerate(DE[n]):
        c = the(w); L = 'zh' if i % 2 else 'en'; sai = i in SAI[n]; x = the(DE[n][(i + 2) % 5]) if sai else c
        Q.append(dict(say=dict(t=c[L], l=L, a=c['a_' + L]), py=c['py'] if L == 'zh' else '', tf=True, ans=int(sai), opts=['✓', '✗'], img=x['img'], desc=x['en']))
    return dict(type='de', qs=Q)
CNCU = {n: next(dict(x, note='') for x in D['days'][str(n)]['steps'] if x['type'] == 'cn') for n in range(49, 57)}
chu = set(); CU = {n: list(D['days'][str(n)]['steps']) for n in range(49, 57)}
for n in range(49, 57):
    d = D['days'][str(n)]; S = {}; [S.setdefault(x['type'], x) for x in d['steps']]
    k, a, b, lab, sub, vai = SACH[n]; out = []
    ON5 = [dict(the(w), f_en=e, f_zh=z) for w, e, z in ON[n]]; TIM = [dict(w=c['w'], en=c['f_en'], zh=c['f_zh'], img=c['img']) for c in ON5]
    qon = []
    for i, c in enumerate(ON5): qon.append(dict(the=c, L='zh' if i % 2 and c['a_zh'] else 'en', opts=[ON5[(i + j) % 5]['img'] for j in (0, 1 + i % 2, 3 + i % 2)]))
    out.append(dict(type='on', lab='Nhớ lại', sub='5 từ cũ có trong sách hôm nay', qs=qon))
    if n == 49: out.append(tm(n))
    if n in MAU: out.append(mau(n))
    Sc = trang(k, a, b)
    if n in TRONG:
        for L in ('en', 'zh'):
            for so, trong, dung, nhieu in TRONG[n][L]:
                g = Sc[so]; assert g['so'] == so and trong in g[L], (n, so, trong, g[L])
                g['q_' + L] = dict(trong=trong, opts=[the(dung)] + [the(w) for w in nhieu])
    if n in DOC:
        for L in ('en', 'zh'):
            for so in DOC[n][L]: Sc[so]['doc_' + L] = 1
    out.append(dict(type='sach', rules=LUAT[vai], vai=vai, lab=lab, sub=sub, scenes=Sc, tim=TIM))
    if n in HIEU: out.append(hieu(n, k))
    if n in TM and n > 49: out.append(tm(n))
    if n == 51: out.append(dict(D49, lab='Truyện ngắn: Job Day', sub='Con nghe thêm một truyện ngắn'))
    if n == 49:   # truyện ngắn: bỏ câu "今天是学校的职业日" (职业 con chưa học), giọng cắt từ 1,58 giây
        D49 = json.loads(json.dumps(S['truyen'])); g = D49['scenes_zh'][0]; f = f'{THU}/truyen-51-zh.mp3'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1.58', '-i', g['a_zh'], '-b:a', '64k', f'{RA}/{f}'], check=True); PK[f] = open(f'{RA}/{f}', 'rb').read()
        g['zh'] = g['zh'].split('！', 1)[1]; g['py'] = g['py'].split('! ', 1)[1]; g['a_zh'] = f
    cu = [dict(x, lai=1) for x in them(n - 1)] if n > 49 else []
    out.append(dict(type='them', lab='Trang thêm', sub='2 trang mới' + (' + nghe lại 2 trang hôm qua' if cu else ''), scenes=cu + them(n), tim=TIM))
    TT = them(n); qcs = []
    for src, L, trong, dung, nhieu in CS.get(n, []):
        g = TT[int(src[1])] if isinstance(src, str) else trang(k, src, src)[1]
        assert g[L].count(trong) >= 1, (n, src, trong)
        img = g.get('img') or g['imgs'][0]
        qcs.append(dict(L=L, truoc=g[L].split(trong, 1)[0], sau=g[L].split(trong, 1)[1], trong=trong, py=g['py'], img=img, a=g['a_' + L], cau=g[L], opts=[the(dung)] + [the(w) for w in nhieu]))
    if qcs: out.append(dict(type='cs', lab='Câu trong sách', sub='Điền từ vào câu con vừa đọc', qs=qcs))
    for t in ('cn', 'pdn', 'noi', 'tl'):
        if t == 'tl' and n in TL:
            out.append(dap(n))
        elif t == 'cn': out.append(CNCU[CN.get(n, n)])
        elif t == 'pdn' and n in PDN: out.append(dict(type='pdn', model_first=False, items=[cau(n, e) for e in PDN[n]]))
        elif t == 'noi' and n in NOI: out.append(noi(n))
    if n == 56:
        out.append(dict(type='ke', lab='Con kể lại', sub='Nhìn tranh, con tự nói nghề', items=[{x: y for x, y in t.items()} for t in trang(k, 1, 14)[1:] if t['so'] in KE]))
    en3, go2, z = VIET[n]; zc = ZC[z]; z = z.replace('我', ''); chu |= set(z)
    out.append(dict(type='viet', lab='Con viết', sub='5 từ tiếng Anh · 1 từ tiếng Trung', qs=[dict(the(w), kieu='ghep') for w in en3] + [dict(the(w), kieu='go') for w in go2] + [dict(kieu='han', zh=z, py=zc['py'].replace('wǒ ', ''), en=zc['en'].replace('my ', ''), img=zc['img'], a_en=au('en', zc['en'].replace('my ', '')), a_zh=au('zh', z))]))
    out.append(dict(type='goi', **{'from': 'bài hôm nay'}, lab='Gọi lại', sub='Từ của bài hôm nay, con tự nói', cards=[CARD[w] for w in GOI[n]]))
    if n in DE: out.append(de(n))
    d['steps'] = out; d['t'], d['goal'], h_ = TEN[n]; d['hero'] = ANH[k, h_]
def giay(st):   # ước lượng giây cho một bước
    n = len(st.get('cards') or st.get('qs') or st.get('items') or st.get('turns') or [1]); t = st['type']
    if t in ('truyen', 'sach', 'them'):
        S = st.get('scenes') or st['scenes_en'] + st['scenes_zh']; g = 0
        for x in S:
            for a, tx in ((x.get('a_en'), x['en']), (x.get('a_zh'), x['zh'])):
                if not tx: continue
                b = len(PK[a]) / 7000 if a in PK else os.path.getsize(a) / 6000 if a else len(tx.split()) * .55 + 1
                g += b + 1
        g += sum(8 for x in S for L in ('en', 'zh') if 'q_' + L in x) + sum(6 for x in S for L in ('en', 'zh') if 'doc_' + L in x)
        return g + 8
    if t == 'tm': return 6 + sum(7 if d['k'] == 'day' else 6 for d in st['ds'])
    if t == 'mau': return 6 + sum(14 if not x['n_en'] else 26 for g in st['nhom'] for x in g['items'])
    if t == 'viet': return 165
    return 6 + n * dict(nen=8, the=8, cn=35, pdn=16, game=8, noi=8, cham=8, tl=14, dap=15, hieu=12, goi=11, de=9, ke=26, on=9, cs=12).get(t, 10)
def bang_on():   # mỗi từ ôn gặp mấy lần, ở mấy dạng bước, trong ngày
    kem = []
    for n in range(49, 57):
        for w, e, z in ON[n]:
            loai = {}
            for st in D['days'][str(n)]['steps']:
                t = st['type']; c = 0
                if t in ('sach', 'them'):
                    for x in st['scenes']: c += bool(re.search(r'\b' + e, x['en'], re.I)) + (z in x['zh'])
                elif t in ('on',): c = sum(q['the']['w'] == w for q in st['qs'])
                elif t == 'cs': c = sum(q['opts'][0]['w'] == w for q in st['qs'])
                elif t == 'goi': c = sum(x['en'] == w for x in st['cards'])
                elif t in ('pdn', 'cn', 'noi', 'tl', 'viet', 'ke', 'tm', 'mau', 'de', 'dap', 'hieu'):
                    js = json.dumps(st, ensure_ascii=False); c = len(re.findall(r'"(?:en|zh|w|t|q|a)": "[^"]*(?:\b' + re.escape(w) + r'\b|' + z + ')', js, re.I))
                if c: loai[t] = c
            dien = sum(q['opts'][0]['w'] == w for st in D['days'][str(n)]['steps'] if st['type'] == 'sach' for x in st['scenes'] for q in (x.get('q_en'), x.get('q_zh')) if q)
            if dien: loai['điền trong sách'] = dien
            if len(loai) < 4 or sum(loai.values()) < 5: kem.append((n, w, loai))
            print('  ', n, w, sum(loai.values()), 'lần,', len(loai), 'dạng', loai)
    print('CHƯA ĐẠT (>=5 lần, >=4 dạng):', kem)
def kiem_chua_day():   # không từ nào được dùng trước khi dạy. BIET = từ đã gặp ở Little Seed, Seedling, Canopy ngày 1–48 (lt/biet.py)
    import pickle, jieba; jieba.setLogLevel(60); p = os.environ.get('BIET', '/tmp/claude-0/s/250010202848/scratchpad/lt/biet.pkl')
    if not os.path.exists(p): return print('KHÔNG có tệp từ đã biết, bỏ qua bước kiểm')
    (EN, TE, ZH, TZ), _ = pickle.load(open(p, 'rb')); zall = ''.join(z for _, z in ZH); bE = {w for w, c in EN.items() if c >= 3} | {x for e in TE for x in e.split()}; bZ = set(TZ)
    CHU = {w for v in TM.values() for w in v}; tE = {}; tZ = {}
    for n, v in TM.items():
        for w in v:
            for x in re.findall(r"[a-z']+", w.lower()): tE.setdefault(x, n)
            tZ.setdefault(CARD[w]['zh'], n)
    moi = {x for x in tE if x not in {y for e in TE for y in e.split()}}   # từ của Unit 6: chỉ tính là biết từ ngày được dạy
    goc = lambda x: [x, x.replace("'s", ''), re.sub('s$', '', x), re.sub('es$', '', x), re.sub('ing$', '', x), re.sub('ies$', 'y', x)]
    loi = {}
    def di(x, o):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in ('note', 'vi', 'loi', 'fe', 'fz', 'desc', 'tim', 'img', 'sub', 'lab', 'type', 'w', 'py', 'k', 'kieu', 'apy', 'from', 'narr', 'nam', 'L', 'rules', 'kieu'): continue
                di(v, o)
        elif isinstance(x, list): [di(v, o) for v in x]
        elif isinstance(x, str) and '/' not in x: o.append(x)
    for n in range(49, 57):
        for bi, st in enumerate(D['days'][str(n)]['steps']):
            o = []; di(st, o); ny = n - 1 if st['type'] == 'on' else n
            for t in o:
                for x in re.findall(r"[a-z]+(?:'[a-z]+)?", t.lower()):
                    g = goc(x); d = [tE[y] for y in g if y in moi]
                    if d: ok = min(d) <= ny
                    else: ok = any(y in bE for y in g)
                    if not ok and x not in ('nam', 'taller', "isn't", 'mom', 'drives', 'narr', 'work', 'works'): loi.setdefault((n, x), set()).add(st['type'])
                for z, d in tZ.items():
                    if z in t and d > ny and z not in bZ and st['type'] != 'truyen': loi.setdefault((n, z), set()).add(st['type'])
                for x in jieba.cut(t):
                    if '\u4e00' <= x[0] <= '\u9fff' and x not in bZ and zall.count(x) < 2 and not any(x in z or z in x for z, d in tZ.items() if d <= ny) and not all(c in zall for c in x): loi.setdefault((n, x), set()).add(st['type'])
    # taller = tall (đã học) + than; isn't được dạy ở Mẫu câu ngày 53
    print('TỪ CHƯA DẠY MÀ ĐÃ DÙNG:', loi or 'không có')
def doc_cham():
    # Giọng thẻ Trung của Canopy đọc nhanh gấp đôi Little Seed (0,15–0,25 giây một âm tiết, Little Seed 0,42–0,55): kéo chậm lại, giữ nguyên cao độ
    import numpy as np
    V = {}
    def di(x):
        if isinstance(x, list): [di(y) for y in x]
        elif isinstance(x, dict):
            for t, a in ((x.get('zh'), x.get('a_zh')), (x.get('t'), x.get('a')) if x.get('l') == 'zh' else (0, 0), (x.get('cau'), x.get('a')) if x.get('L') == 'zh' else (0, 0), (x.get('q'), x.get('a_q')), (x.get('a'), x.get('a_a'))):
                if t and a and isinstance(t, str) and re.search('[\u4e00-\u9fff]', t): V.setdefault(a, t)
            [di(v) for v in x.values()]
    B = {str(n): D['days'][str(n)] for n in range(49, 57)}; di(list(B.values())); doi = {}
    for a, t in V.items():
        if '/u6' in a or not (a.startswith('tai-nguyen/cp/') or '/c-zh' in a or 'truyen-51' in a): continue
        src = dict(input=PK[a]) if a in PK else {}
        w = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '-' if a in PK else a, '-f', 's16le', '-ar', '16000', '-ac', '1', '-'], capture_output=True, **src).stdout, np.int16).astype(float); h = 160
        e = np.array([np.sqrt((w[j:j + h] ** 2).mean()) for j in range(0, len(w) - h, h)]); v = e > e.max() * .03; q = np.where(v)[0]
        am = len(re.findall('[\u4e00-\u9fff]', t)) + 2 * len(re.findall('[A-Za-zÀ-ỹ]+', t)); nhip = v[q[0]:q[-1] + 1].sum() / 100 / am; can = .34 if am <= 5 and not re.search('[。！？]', t) else .27
        if nhip < can * .92:
            tp = max(.6, nhip / can); f = f'{THU}/cham-{hashlib.md5(a.encode()).hexdigest()[:8]}.mp3'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '-' if a in PK else a, '-af', f'atempo={tp:.3f},adelay=60,apad=pad_dur=0.12', '-b:a', '64k', f'{RA}/{f}'], check=True, **src); PK[f] = open(f'{RA}/{f}', 'rb').read(); doi[a] = f; print('  chậm', t, round(nhip, 2), '→', round(nhip / tp, 2))
    J = json.dumps(B, ensure_ascii=False)
    for a, f in doi.items(): J = J.replace(f'"{a}"', f'"{f}"')
    D['days'].update(json.loads(J)); print('đọc chậm lại:', len(doi), 'giọng Trung')
doc_cham()
def kiem_giong():
    T = set()
    def di(x, p):
        if isinstance(x, list): [di(y, p) for y in x]
        elif isinstance(x, dict):
            if 'a_en' in x and x.get('en') and not x['a_en']: T.add(p + ' ' + x['en'])
            if 'a_zh' in x and x.get('zh') and not x['a_zh']: T.add(p + ' ' + x['zh'])
            [di(v, p) for k, v in x.items()]
    for n in range(49, 57): [di(s, f'{n} {s["type"]}') for s in D['days'][str(n)]['steps']]
    print('THẺ, CÂU CHƯA CÓ GIỌNG THU:', T or 'không có')
kiem_giong()
kiem_chua_day()
D['cu'] = {n: round(sum(map(giay, json.loads(json.dumps(CU[n])))) / 60) for n in CU}
for n in range(49, 57): d = D['days'][str(n)]; d['phut'] = round(sum(map(giay, d['steps'])) / 60)
print('phút cũ', D['cu'], 'mới', {n: D['days'][str(n)]['phut'] for n in range(49, 57)}); D['may_n'] = len(set(may)); print('câu chờ thu giọng:', len(set(may)), sorted(set(may)))
D['days'] = {k: v for k, v in D['days'].items() if 49 <= int(k) <= 56}
D['map'] = [dict(b, items=[i for i in b['items'] if i[0] == 'day' and 49 <= i[1] <= 56]) for b in D['map']]; D['map'] = [b for b in D['map'] if b['items']]
D['lop'] = {}
bang_on()
if os.environ.get('WEB'):   # bản gắn vào web thật: tranh, giọng là tệp riêng; RA = thư mục web
    for f, b in PK.items(): open(f'{RA}/{f}', 'wb').write(b)
    G = {n: {k: D['days'][str(n)][k] for k in ('steps', 't', 'goal', 'hero')} | {'ten': SACH[n][3].split(': ', 1)[1]} for n in range(49, 57)}
    open(RA + '/canopy-sach-data.js', 'w', encoding='utf8').write('/* sinh từ cong-cu/mau-u6/dung.py (WEB=1), đừng sửa tay */\nObject.entries(' + json.dumps(G, ensure_ascii=False, separators=(',', ':')) + ').forEach(([n, d]) => SD.days[n] && Object.assign(SD.days[n], d));\n')
    NETD = {c: json.load(open(f'{NET}/hanzi-writer-data-2.0.1/package/{c}.json')) for c in sorted(chu)}
    os.makedirs(RA + '/chung/viet-chu', exist_ok=True)
    open(RA + '/chung/viet-chu/net-chu.js', 'w').write('window.NET_CHU=' + json.dumps(NETD, ensure_ascii=False) + ';')
    shutil.copy(f'{NET}/hanzi-writer-3.7.3/package/dist/hanzi-writer.min.js', RA + '/chung/viet-chu/'); shutil.copy(f'{NET}/hanzi-writer-data-2.0.1/package/ARPHICPL.TXT', RA + '/chung/viet-chu/')
    for f in ('canopy-sach.css', 'canopy-sach.js'): shutil.copy(f'cong-cu/mau-u6/{f}', RA)
    print('gắn vào web xong,', len(PK), 'giọng'); sys.exit()
nd = json.dumps(D['days'], ensure_ascii=False)
D['aumap'] = {k: v for k, v in AU.items() if v and v in nd}
D['reader'] = {} if isinstance(D.get('reader'), dict) else []
def b64(b): return 'data:audio/mpeg;base64,' + base64.b64encode(b).decode()
def goi(ten, ds):
    o = {p: b64(PK.get(p) or open(p, 'rb').read()) for p in sorted(ds) if p in PK or os.path.exists(p)}
    open(f'{RA}/mau/{ten}.js', 'w').write('Object.assign(window.GOI_AM=window.GOI_AM||{},' + json.dumps(o) + ');window.GOI_XONG&&GOI_XONG("' + ten + '");')
    return round(sum(map(len, o.values())) / 1e6, 2)
mp = lambda x: set(re.findall(r'"([^"]+\.mp3)"', json.dumps(x, ensure_ascii=False)))
chung = mp({k: D[k] for k in ('nam_au', 'vi_a', 'vi_tx') if k in D})
nam = mp(D.get('nam_au', {})); ng = {n: mp(D['days'][str(n)]) for n in range(49, 57)}
vi = {t for t in chung - nam if any(t == D.get('vi_tx', {}).get(re.sub(r'\{(en|zh):([^}]*)\}', r'\2', v).strip()) for v in D.get('vi_type', {}).values())}
print('chung', goi('am-chung', nam | vi), 'MB'); [print(n, goi(f'am-{n}', ng[n]), 'MB') for n in ng]
NETD = {c: json.load(open(f'{NET}/hanzi-writer-data-2.0.1/package/{c}.json')) for c in sorted(chu)}
open(RA + '/mau/net-chu.js', 'w').write('window.NET_CHU=' + json.dumps(NETD, ensure_ascii=False) + ';')
shutil.copy(f'{NET}/hanzi-writer-3.7.3/package/dist/hanzi-writer.min.js', RA + '/mau/hanzi-writer.min.js'); shutil.copy(f'{NET}/hanzi-writer-data-2.0.1/package/ARPHICPL.TXT', RA + '/mau/ARPHICPL.TXT')
open(RA + '/canopy-data.js', 'w', encoding='utf8').write('window.SD=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';')
# khung trang: lấy đúng các tệp của web, bỏ phần đăng nhập, video ngoài, sân khấu
BO = ('mo-unit-dau', 'vinh-danh', 'xem-them', 'phep-thuat', 'san-khau', 'seedling-nghi')
h = open('index.html', encoding='utf8').read(); h = h[h.index('</head><body>') + 13:].replace('</body></html>', '')
h = '\n'.join(l for l in h.split('\n') if not any(b in l for b in BO)); h = re.sub(r'\?v=[0-9a-z]+', '', h)
h = re.sub(r'<title>.*?</title>', '<title>Canopy Unit 6 mẫu</title>\n<meta name="claude:search" content="Bản mẫu 8 ngày tự học Unit 6 của web Canopy Anh – Trung: đọc sách, trang thêm, con viết chữ cái và chữ Hán, gọi lại từ cũ. Bấm từng ngày để học thử.">\n<meta name="claude:viewport-fit-sides" content="cover">', h)
h = h.replace('<script src="canopy-data.js"></script>', '<script>try{localStorage.setItem("sdl-gv","true")}catch(e){}</script>\n<script src="canopy-data.js"></script><script src="mau/am-chung.js"></script>')
h += '\n<link rel="stylesheet" href="canopy-sach.css"><script src="mau/net-chu.js"></script><script src="mau/hanzi-writer.min.js"></script>\n<script src="canopy-sach.js"></script><script src="mau-nha.js"></script>\n'
open(RA + '/index.html', 'w', encoding='utf8').write(h)
H = os.path.join(GOC, 'cong-cu/mau-u6')
for f in ('canopy-sach.css', 'canopy-sach.js', 'mau-nha.js'): shutil.copy(f'{H}/{f}', RA)
for f in re.findall(r'(?:src|href)="([^"]+\.(?:js|css))"', h):
    if f.startswith(('http', 'mau', 'canopy-sach', 'canopy-data')): continue
    os.makedirs(os.path.dirname(f'{RA}/{f}') or RA, exist_ok=True); t = open(f, encoding='utf8').read()
    if f == 'seedling-may-chu.js': t = re.sub(r"const SDL_API = '[^']*'", "const SDL_API = ''", t)
    open(f'{RA}/{f}', 'w', encoding='utf8').write(t)
for f in set(re.findall(r'"([^"]+\.(?:webp|png|jpg|svg))"', json.dumps(D['days'], ensure_ascii=False))) | {v[1] for v in D['who'].values() if v[1]}:
    if os.path.exists(f): os.makedirs(os.path.dirname(f'{RA}/{f}'), exist_ok=True); shutil.copy(f, f'{RA}/{f}')
    elif not os.path.exists(f'{RA}/{f}'): print('THIẾU TRANH', f)
print('câu chờ thu giọng:', len(set(may))); print('\n'.join(dict.fromkeys(may)))
