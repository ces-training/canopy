"""Đóng truyện web thành sách A5 (bìa, mục lục, truyện) – 0 đồng, không gọi mạng.
python3 sach.py <Canopy|Little Seed|Seedling> <du-lieu.json> <thư mục ra> [key ...]"""
import json, os, sys, re, io, html, hashlib, subprocess
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); WB = os.path.join(HERE, '..', 'workbook'); E = html.escape
LV, DATA, OUT = sys.argv[1:4]; ONLY = sys.argv[4:]; os.makedirs(OUT + '/img', exist_ok=True)
PY = json.load(open(os.path.join(HERE, 'pinyin-ten.json'), encoding='utf-8'))
TOPIC = {'mo': 'Hello, Canopy! · 你好，Canopy！', 'on2': 'Review 2 · 复习（二）', 'cuoi': 'Final review · 总复习', 'le': 'Festivals · 节日'}
thieu = set()
def py(z):
    if z not in PY: thieu.add(z)
    return PY.get(z, '')
def jpg(p, w=780 if LV == 'Canopy' else 700, q=88 if LV == 'Canopy' else 82):
    f = f"{OUT}/img/{hashlib.md5((p + str(w)).encode()).hexdigest()[:12]}.jpg"
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(p):
        im = Image.open(p).convert('RGB')
        if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(f, quality=q, optimize=True)
    return 'img/' + os.path.basename(f)
# lỗi ghép âm tiết, viết hoa trong pinyin của dữ liệu web (sửa trên bản in, chưa sửa trên web)
SUA = {'([Ss])hēngrìkuàilè': r'\1hēngrì kuàilè', 'Shèngdànkuàilè': 'Shèngdàn kuàilè', '([Xx])īngqīyì': r'\1īngqīyī', 'gètóu': 'ge tóu', 'dàtóu': 'dà tóu', 'dàzuǐba': 'dà zuǐba',
       'èrhào': 'èr hào', 'hǎorìzi': 'hǎo rìzi', 'zuòzuo yè': 'zuò zuòyè', 'běijīng': 'Běijīng', 'shànghǎi': 'Shànghǎi', 'zhōngguó': 'Zhōngguó', 'zhōngqiūjié': 'Zhōngqiūjié',
       'wànshèngjié': 'Wànshèngjié', '([Yy])ì qǐ': r'\1ìqǐ', 'jiā rén': 'jiārén', 'guān xi': 'guānxi', "báitiān é": "bái tiān'é", '([Tt])ài yang': r'\1àiyang', 'hóngdēng lóng': 'hóng dēnglong', 'zhè lǐ': 'zhèlǐ', '([Nn])à li': r'\1àli', '([Bb])àobào': r'\1àobao', '([Dd])ōngdong dōng': r'\1ōng dōng dōng', '[Ss]hèngdànlǎorén': 'Shèngdàn Lǎorén', '([Mm])ō mō': r'\1ōmo', 'Sānshí yì tiān': 'Sānshíyī tiān', 'dēnglóng': 'dēnglong', '([Cc])hángshòu miàn': r'\1hángshòumiàn'}
def tidy(t):
    t = re.sub(r'\s+([！。，？、；：,.!?])', r'\1', t)
    for a, b in {'！': '!', '。': '.', '，': ',', '？': '?', '、': ',', '；': ';', '：': ':', '（': '(', '）': ')', '……': '…'}.items(): t = t.replace(a, b)
    t = re.sub(r' {2,}', ' ', re.sub(r'([!.?,:;])(?=[^\W\d_])', r'\1 ', t)).strip()
    t = re.sub(r':\s*"\s*', ': "', t)
    for a, b in SUA.items(): t = re.sub(r'(?<![^\W\d_])' + a + r'(?![^\W\d_])', b, t)
    return re.sub(r'(^|[.!?] )([^\W\d_])', lambda m: m[1] + m[2].upper(), t)
def loi(L, l):
    ai = [q['w'] for q in L]; ten = len({(a or [''])[0] for a in ai}) > 1 or LV != 'Canopy'; o = ''
    for q in L:
        w = q['w']; n = f'<b class="w">{E(w[0] if l == "en" else w[-1])}:</b> ' if ten and w and w[0] else ''
        o += f'<div class="{l}">{n}{E(q["t"])}</div>'
        if l == 'zh': o += f'<div class="py">{E(tidy(q["py"]))}</div>'
    return o
def dong(i, r, n):
    return f'<div class="srow n{n}"><span class="sc">{i}</span><img class="pi" src="{jpg(r["img"])}"><div class="tx">{loi(r["en"], "en")}{loi(r["zh"], "zh")}</div></div>'
def chia(n):
    if n <= 4: return [n]
    k = -(-n // 4); a = [n // k + (i < n % k) for i in range(k)]; return a
CSS = open(os.path.join(WB, 'reader.css'), encoding='utf-8').read().replace('@import url(wb.css);', '')
CSS = open(os.path.join(WB, 'wb.css'), encoding='utf-8').read().replace('url(fonts/', f'url(file://{os.path.abspath(WB)}/fonts/') .replace('@page{size:A4;margin:0}', '') + CSS + '''
.rows{flex:1;min-height:0;margin-bottom:6.5mm;gap:2.4mm}.srow{flex:1 1 0;min-height:0}
.n1{flex-direction:column;justify-content:center;gap:5mm}.n1 .pi{width:112mm;height:112mm}.n1 .tx{flex:none;width:112mm}
.n2 .pi{width:64mm;height:64mm}.n3 .pi{width:50mm;height:50mm}.n4 .pi{width:37mm;height:37mm}
.chat.n4 .pi{width:33mm;height:33mm}.tx{justify-content:center}.en{font:700 11.4pt/1.24 Andika!important}.zh{font:500 11pt/1.32 'Noto Sans CJK SC',Andika!important;margin-top:.7mm}.py{font-size:7.7pt!important}
.n4 .en{font-size:10.3pt!important}.n4 .zh{font-size:10pt!important}.n4 .py{font-size:7.1pt!important}.n4 .tx{gap:.4mm}
/* chữ dày */.srow.chat .en{font-size:9.2pt!important}.srow.chat .zh{font-size:8.9pt!important}.srow.chat .py{font-size:6.6pt!important}.srow.chat .tx{gap:.1mm}
.w{color:var(--red-d)}.ml{display:flex;flex-direction:column;gap:2mm}.ml div{display:flex;align-items:center;gap:3mm;border:.35mm solid var(--line);border-radius:3mm;padding:1.7mm 3mm}
.ml img{width:15mm;height:15mm;object-fit:cover;border-radius:2mm}.ml p{margin:0;flex:1;font:700 11.4pt/1.2 Andika}.ml p span{display:block;font:500 9.6pt 'Noto Sans CJK SC'}.ml p i{font:400 7.4pt Andika;color:var(--mut);margin-left:1.6mm}.ml em{font:800 13pt 'Baloo 2';color:var(--red)}
'''
def dung(u):
    en, zh = [x.strip() for x in TOPIC.get(u['key'], u['topic']).split(' · ')][:2]
    dai = 't' in u   # Little Seed, Seedling: một truyện dài nhiều phần
    ten = {'mo': 'Welcome', 'on2': 'Units 5–8', 'cuoi': 'Final review', 'le': 'Festivals'}.get(u['key'], u['name'])
    H = u['t'] if dai else en; Z = u['z'] if dai else zh; kieu = 'Part' if dai else 'Story'
    pages = []; ml = []; no = 3
    for k, s in enumerate(u['st'], 1):
        ml.append((k, s, no)); a = 0; C = chia(len(s['rows']))
        for pi, n in enumerate(C):
            pg = f' · page {pi + 1}/{len(C)}' if len(C) > 1 else ''
            rows = ''.join(dong(i + 1, s['rows'][i], n) for i in range(a, a + n)); a += n
            pages.append(f'<div class="rp"><div class="rhd"><span class="sn">{k}</span><div class="tt"><b>{E(s["t"])}</b><span>{E(s["z"])}<i>{E(py(s["z"]))}</i></span><small>{kieu} {k} of {len(u["st"])}{pg}</small></div></div>'
                         f'<div class="rows">{rows}</div><div class="rft"><span>{LV} · Web stories · {E(ten)}</span><span>{no}</span></div></div>'); no += 1
    bia = u['st'][0]['rows'][-1]['img'] if not dai else u['st'][0]['rows'][0]['img']
    cover = (f'<div class="rp cream" style="align-items:center;text-align:center;gap:3mm;padding-top:10mm"><div style="font:800 11pt \'Baloo 2\';color:#B8141C;letter-spacing:1.6pt">ANH – TRUNG – KIDS</div>'
             f'<div style="font:800 34pt/1 \'Baloo 2\';color:#E3262E">{LV}</div><div style="font:800 15pt/1.1 \'Baloo 2\'">Web stories <span style="font:500 13pt \'Noto Sans CJK SC\'">网上故事</span></div><div class="py" style="margin-top:-2.4mm">Wǎngshàng gùshi</div>'
             f'<div style="position:relative;width:104mm;height:104mm"><img src="{jpg(bia, 1000, 90)}" style="width:100%;height:100%;object-fit:cover;border-radius:4mm;border:1mm solid #FFC72C"><img src="logo.png" style="position:absolute;left:3mm;top:3mm;width:14mm;background:#ffffffd0;border-radius:1.5mm;padding:.8mm"></div>'
             f'<div style="font:700 {15 if len(H) < 24 else 13}pt \'Baloo 2\';background:#FFC72C;border-radius:3mm;padding:1.2mm 6mm">{E(ten)}{"" if H == ten else " · " + E(H)}</div>'
             f'<div style="font:500 13pt \'Noto Sans CJK SC\'">{E(Z)}</div><div class="py" style="margin-top:-2mm">{E(py(Z))}</div>'
             '<div style="font:400 11pt Andika;display:flex;gap:3mm;align-items:flex-end;width:104mm;margin-top:auto;margin-bottom:3mm">My name: <i style="flex:1;border-bottom:.35mm solid #666;height:6mm"></i></div></div>')
    toc = (f'<div class="rp"><div class="rhd"><span class="sn">★</span><div class="tt"><b>{"Parts of the story" if dai else "Stories"}</b><span>目录<i>Mùlù</i></span><small>{LV} · {E(ten)}</small></div></div><div class="ml">'
           + ''.join(f'<div><img src="{jpg(s["rows"][0]["img"], 260)}"><p>{k}. {E(s["t"])}<span>{E(s["z"])}<i>{E(py(s["z"]))}</i></span></p><em>{p}</em></div>' for k, s, p in ml) + f'</div><div class="rft"><span>{LV} · Web stories · {E(ten)}</span><span>2</span></div></div>')
    return ''.join([cover, toc] + pages), len(pages) + 2, H, dai
def main():
    from playwright.sync_api import sync_playwright
    im = Image.open(os.path.join(HERE, 'ces-logo.webp')); im.save(OUT + '/logo.png')
    D = json.load(open(DATA, encoding='utf-8'))
    if isinstance(D, dict): D = D[LV.lower().replace(' ', '-')]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for u in D:
            if ONLY and u['key'] not in ONLY: continue
            body, n, H, dai = dung(u); f = f"{OUT}/{u['key']}.html"
            open(f, 'w', encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{body}')
            pg.goto('file://' + os.path.abspath(f)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
            K = '''()=>[...document.querySelectorAll('.srow')].filter(r=>{const t=r.querySelector('.tx').getBoundingClientRect(),b=r.getBoundingClientRect();return t.height>b.height-6||t.bottom>b.bottom-3})'''
            c = pg.evaluate(K + '.map(r=>r.classList.add("chat")).length'); d = pg.evaluate(K + '.length')
            pg.evaluate(K + '.forEach(r=>r.style.outline="1mm solid red")'); tr = pg.evaluate("()=>[...document.querySelectorAll('.rp')].filter(p=>p.scrollHeight>p.clientHeight+1||[...p.querySelectorAll('.rows,.ml')].some(x=>x.getBoundingClientRect().bottom>p.getBoundingClientRect().bottom-18)).length")
            so = {'mo': '00', 'on2': '08b', 'cuoi': '13', 'le': '14'}.get(u['key']) or u['key'][1:].zfill(2)
            nm = re.sub(r"[^\w .-]", '', H.replace('&', 'and')).strip(' .')
            ten = f"Unit {so}. {nm}" if u['key'][0] == 'u' else {'mo': '00. Mở khoá - ôn Seedling', 'on2': 'Unit 08b. Ôn Unit 5-8', 'cuoi': 'Unit 13. Ôn cuối khoá', 'le': 'Unit 14. Lễ hội'}[u['key']]
            if not dai: ten += f" - {len(u['st'])} truyện"
            out = f"{OUT}/{ten}.pdf"; pg.pdf(path=out, width='148mm', height='210mm', print_background=True)
            print(f"{os.path.getsize(out) / 1e6:.1f} MB  {n} trang  chữ nhỏ {c}  còn tràn {d}/{tr}  {ten}")
        b.close()
    if thieu: print('THIẾU pinyin tên:', json.dumps(sorted(thieu), ensure_ascii=False))
main()
