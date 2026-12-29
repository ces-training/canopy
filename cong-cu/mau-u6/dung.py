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
for w, (z, py) in DIEN.items(): CARD[w] = dict(CARD[w], zh=z, py=py)
AUL = {k.lower().rstrip('!.?！。？'): v for k, v in AU.items() if v}
au = lambda l, t: AUL.get((l + ':' + t).lower().rstrip('!.?！。？'), '')
THU = 'tai-nguyen/sach' if os.environ.get('WEB') else 'mau/sach'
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
may = []
def them(n):
    o = []
    for t in THEM[n]:
        a, z = au('en', t[0]), au('zh', t[1]); may.extend(x for x, y in ((t[0], a), (t[1], z)) if not y)
        o.append(dict(imgs=[CARD[w]['img'] for w in t[3]], kieu=t[4] if len(t) > 4 else '', en=t[0], zh=t[1], py=t[2], a_en=a, a_zh=z))
    return o
def the(w): c = CARD[w]; return dict(w=w, en=w, zh=c['zh'], py=c['py'], img=c['img'], a_en=c.get('a_en') or au('en', w), a_zh=c.get('a_zh') or '')
chu = set(); CU = {n: list(D['days'][str(n)]['steps']) for n in range(49, 57)}
for n in range(49, 57):
    d = D['days'][str(n)]; S = {}; [S.setdefault(x['type'], x) for x in d['steps']]
    k, a, b, lab, sub = SACH[n]; out = []
    ON5 = [dict(the(w), f_en=e, f_zh=z) for w, e, z in ON[n]]; TIM = [dict(w=c['w'], en=c['f_en'], zh=c['f_zh'], img=c['img']) for c in ON5]
    qon = []
    for i, c in enumerate(ON5): qon.append(dict(the=c, L='zh' if i % 2 and c['a_zh'] else 'en', opts=[ON5[(i + j) % 5]['img'] for j in (0, 1 + i % 2, 3 + i % 2)]))
    out.append(dict(type='on', lab='Nhớ lại', sub='5 từ cũ có trong sách hôm nay', qs=qon))
    if 'the' in S: out.append(S['the'])
    out.append(dict(type='sach', lab=lab, sub=sub, scenes=trang(k, a, b), tim=TIM))
    if n == 51: out.append(dict(D49, lab='Truyện ngắn: Job Day', sub='Truyện web được giữ lại'))
    if n == 49: D49 = S['truyen']
    cu = [dict(x, lai=1) for x in them(n - 1)] if n > 49 else []
    out.append(dict(type='them', lab='Trang thêm', sub='2 trang mới' + (' + nghe lại 2 trang hôm qua' if cu else ''), scenes=cu + them(n), tim=TIM))
    TT = them(n); qcs = []
    for src, L, trong, dung, nhieu in CS[n]:
        g = TT[int(src[1])] if isinstance(src, str) else trang(k, src, src)[1]
        assert g[L].count(trong) >= 1, (n, src, trong)
        img = g.get('img') or g['imgs'][0]
        qcs.append(dict(L=L, truoc=g[L].split(trong, 1)[0], sau=g[L].split(trong, 1)[1], trong=trong, py=g['py'], img=img, a=g['a_' + L], cau=g[L], opts=[the(dung)] + [the(w) for w in nhieu]))
    out.append(dict(type='cs', lab='Câu trong sách', sub='Điền từ vào câu con vừa đọc', qs=qcs))
    for t in ('cn', 'pdn', 'noi', 'tl'):
        if t == 'tl' and n in TL:
            it = []
            for q, qp, r, rp in TL[n]:
                x, y = au('zh', q), au('zh', r); may.extend(v for v, w in ((q, x), (r, y)) if not w); it.append(dict(q=q, py=qp, a=r, apy=rp, a_q=x, a_a=y))
            out.append(dict(type='tl', items=it))
        elif t in S: out.append(S[t])
    if n == 56:
        out.append(dict(type='ke', lab='Con kể lại', sub='Nhìn tranh, con tự nói nghề', items=[{x: y for x, y in t.items()} for t in trang(k, 1, 14)[1:] if t['so'] in KE]))
    en3, go2, z = VIET[n]; zc = ZC[z]; z = z.replace('我', ''); chu |= set(z)
    out.append(dict(type='viet', lab='Con viết', sub='5 từ tiếng Anh · 1 từ tiếng Trung', qs=[dict(the(w), kieu='ghep') for w in en3] + [dict(the(w), kieu='go') for w in go2] + [dict(kieu='han', zh=z, py=zc['py'].replace('wǒ ', ''), en=zc['en'].replace('my ', ''), img=zc['img'], a_en=au('en', zc['en'].replace('my ', '')), a_zh=au('zh', z))]))
    out.append(dict(type='goi', **{'from': 'bài hôm nay'}, lab='Gọi lại', sub='Từ của bài hôm nay, con tự nói', cards=[CARD[w] for w in GOI[n]]))
    if 'de' in S: out.append(S['de'])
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
        return g + 8
    if t == 'viet': return 165
    return 6 + n * dict(nen=8, the=8, cn=35, pdn=16, game=8, noi=8, cham=8, tl=14, goi=11, de=9, ke=26, on=9, cs=12).get(t, 10)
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
                elif t in ('pdn', 'cn', 'noi', 'tl', 'viet', 'ke', 'the', 'de'):
                    js = json.dumps(st, ensure_ascii=False); c = len(re.findall(r'"(?:en|zh|w|t|q|a)": "[^"]*(?:\b' + re.escape(w) + r'\b|' + z + ')', js, re.I))
                if c: loai[t] = c
            if len(loai) < 4 or sum(loai.values()) < 5: kem.append((n, w, loai))
            print('  ', n, w, sum(loai.values()), 'lần,', len(loai), 'dạng', loai)
    print('CHƯA ĐẠT (>=5 lần, >=4 dạng):', kem)
D['cu'] = {n: round(sum(map(giay, json.loads(json.dumps(CU[n])))) / 60) for n in CU}
for n in range(49, 57): d = D['days'][str(n)]; d['phut'] = round(sum(map(giay, d['steps'])) / 60)
print('phút cũ', D['cu'], 'mới', {n: D['days'][str(n)]['phut'] for n in range(49, 57)}); D['may_n'] = len(set(may))
D['days'] = {k: v for k, v in D['days'].items() if 49 <= int(k) <= 56}
D['map'] = [dict(b, items=[i for i in b['items'] if i[0] == 'day' and 49 <= i[1] <= 56]) for b in D['map']]; D['map'] = [b for b in D['map'] if b['items']]
D['lop'] = {}
bang_on()
if os.environ.get('WEB'):   # bản gắn vào web thật: tranh, giọng là tệp riêng; RA = thư mục web
    for f, b in PK.items(): open(f'{RA}/{f}', 'wb').write(b)
    G = {n: {k: D['days'][str(n)][k] for k in ('steps', 't', 'goal', 'hero')} | {'ten': SACH[n][3].split(': ', 1)[1].replace(' (lần 2)', '')} for n in range(49, 57)}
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
