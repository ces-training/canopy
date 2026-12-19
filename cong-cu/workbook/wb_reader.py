"""Reader A5 Canopy Unit 1: 7 truyện web (ngày 5–10 và 12; ngày 11 là bản ôn nằm trọn trong ngày 12) in NGUYÊN VẸN, đủ cảnh, đúng thứ tự, mỗi trang có mã QR nghe.
Chạy (trong thư mục này):
    node dump_reader.js story/reader_u1.json      # lấy truyện từ canopy-data.js
    python3 wb_reader.py                          # → out/wb_reader_u1.html
    python3 wb_reader.py tracks                   # → nghe/t/u1-r*.mp3 (ghép từ giọng đã có, không tốn khoá)
    python3 wb_render.py out/wb_reader_u1.html out/Canopy_Reader_U1.pdf A5 .rp
Trang cho con không có chữ Việt. Không gọi mạng, không dùng khoá."""
import json, os, re, subprocess, sys
from wb_lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
R = json.load(open(os.path.join(HERE, 'story', 'reader_u1.json'), encoding='utf-8'))
TOTAL = len(R)

# ---- tên truyện: bản Trung của ngày 11 để trống trong dữ liệu web nên bổ sung; ngày 12 viết dấu ngoặc đủ rộng
TITLE_ZH = {12: '今天星期几？'}
TITLE_EN = {12: 'What Day Is It?'}      # ngày 12 là truyện ôn duy nhất trong sách: bỏ chữ (2)
REVIEW = {12}                           # truyện ôn: ghi nhãn Review story
# pinyin của tên truyện (đối chiếu CC-CEDICT + pypinyin 19/12): 早上 zao3 shang5, 日子 ri4 zi5, 滴答 di1 da1, 星期 xing1 qi1
TITLE_PY = {5: 'Xīngqīyī de zǎoshang', 6: 'Zhōumò', 7: "Shí'èr gè yuè", 8: 'Kàn rìlì', 9: 'Dīdā dīdā', 10: 'Shàngxué de rìzi',
            12: 'Jīntiān xīngqī jǐ?'}
def tname(s):
    """(tên Anh, tên Trung, pinyin) của một truyện, có xử lý riêng cho truyện ôn ngày 12."""
    d = s['day']
    return TITLE_EN.get(d, s['title']), TITLE_ZH.get(d) or s['title_zh'], TITLE_PY[d]
def zhp(zh, py):
    """Chữ Trung kèm pinyin cùng một dòng (dùng ở tiêu đề trang)."""
    return f'{E(zh)}<i>{E(py)}</i>'

# ---- chia trang: (số thứ tự truyện, [các đoạn cảnh]) – không cắt hay gộp truyện nào
SPLIT = {5: [(0, 3)], 6: [(0, 4)], 7: [(0, 3), (3, 5)], 8: [(0, 4)], 9: [(0, 4)], 10: [(0, 3)], 12: [(0, 4), (4, 8)]}
IDX = {s['day']: k for k, s in enumerate(R, 1)}   # số thứ tự truyện trong sách (ngày 12 là truyện 7)
# ---- giọng Trung của ngày 10 gộp 2 câu trong một file: cắt ở quãng nghỉ giữa "玩。" và "星期天" (4,9 giây)
D10 = os.path.join(HERE, 'out', 'd10')
D10_SRC0 = 'tai-nguyen/cp/giong/zh_58f14994e9.mp3'   # 星期一到星期五，Bông去学校。星期六，星期天，Bông不去学校。  → cắt ở 3,25 s
D10_SRC1 = 'tai-nguyen/cp/giong/zh_5be6001395.mp3'   # 周末，Bông和Leo在游泳池边玩。星期天，他们去看猴子。太好了！ → cắt ở 4,9 s
def cut_d10():
    os.makedirs(D10, exist_ok=True)
    for src, t, n1, n2 in ((D10_SRC0, 3.25, 'z0A', 'z0B'), (D10_SRC1, 4.9, 'z1A', 'z1B')):
        f = os.path.join(REPO, src)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-t', str(t), '-c:a', 'libmp3lame', '-b:a', '48k', os.path.join(D10, n1 + '.mp3')], check=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-ss', str(t), '-c:a', 'libmp3lame', '-b:a', '48k', os.path.join(D10, n2 + '.mp3')], check=True)

def tidy_py(t):
    """Chấm câu trong dòng pinyin: bỏ khoảng trắng trước dấu, đổi dấu CJK sang dấu Latin."""
    t = re.sub(r'\s+([！。，？、；：])', r'\1', t)
    for a, b in {'！': '!', '。': '.', '，': ',', '？': '?', '、': ',', '；': ';', '：': ':', '（': '(', '）': ')'}.items():
        t = t.replace(a, b)
    return t.strip()

def code_of(day, part, nparts):
    return f'u1-r{IDX[day]}' + ('ab'[part] if nparts > 1 else '')

def zh_audio(day, i, p):
    """Danh sách file giọng Trung của cảnh i (ngày 10: ba cảnh dùng các đoạn đã cắt theo câu, khớp với lời trên trang)."""
    if day == 10:
        return [[os.path.join(D10, 'z0A.mp3')], [os.path.join(D10, 'z0B.mp3'), os.path.join(D10, 'z1A.mp3')], [os.path.join(D10, 'z1B.mp3')]][i]
    return [p['a_zh']]

# ---------- trang ----------
def rhd(sn, title, title_zh, code, part, nparts, title_py='', review=False):
    rv = ' · Review story 复习故事 fùxí gùshi' if review else ''
    pg = f' · page {part + 1}/{nparts}' if nparts > 1 else ''
    return (f'<div class="rhd"><span class="sn">{sn}</span><div class="tt"><b>{E(title)}</b><span>{zhp(title_zh, title_py)}</span>'
            f'<small>Story {sn} of {TOTAL}{pg}{rv}</small></div>{qr(code, "Listen", "听一听")}</div>')

def rft(left, no):
    return f'<div class="rft"><span>{E(left)}</span><span>{no}</span></div>'

def srow(i, p, n):
    big = n <= 3
    pic = 52 if big else 37.5
    en_sz, zh_sz, py_sz = (12.4, 12, 8.4) if big else (10.9, 10.4, 7.6)
    return (f'<div class="srow"><span class="sc">{i}</span>'
            f'<img class="pi" style="width:{pic}mm;height:{pic}mm" src="{ROOT_REL}/{pic_path(p["img"])}">'
            f'<div class="tx" style="--pyz:{py_sz}pt"><div class="en" style="font-size:{en_sz}pt">{E(p["en"])}</div>'
            f'<div class="zh" style="font-size:{zh_sz}pt">{E(p["zh"])}</div><div class="py">{E(tidy_py(p["py"]))}</div></div></div>')

def story_pages(start_no):
    pages = []; no = start_no
    for k, s in enumerate(R, 1):
        day = s['day']; parts = SPLIT[day]
        tz = TITLE_ZH.get(day) or s['title_zh']
        te = TITLE_EN.get(day, s['title'])
        for pi, (a, b) in enumerate(parts):
            rows = ''.join(srow(i + 1, s['panels'][i], b - a) for i in range(a, b))
            extra = ''
            if day == 7 and pi == 1:        # trang chỉ có 2 cảnh: thêm ô luyện hỏi đáp về tháng
                extra = ('<div class="rbox"><h4>Your turn!  说一说。 <span style="font:400 7.4pt Andika;color:var(--mut)">Shuō yi shuō.</span></h4>'
                         '<div class="l">What month is it now?</div><div class="lz">现在是几月？</div>'
                         '<div class="py" style="font-size:7.6pt">Xiànzài shì jǐ yuè?</div>'
                         '<div style="display:flex;align-items:flex-end;gap:2mm;margin-top:2.2mm"><div class="l" style="margin:0 0 1mm">It\'s</div><div style="flex:1">' + wrow('', 'blank', w=108, h=11) + '</div></div></div>')
            body = rhd(k, te, tz, code_of(day, pi, len(parts)), pi, len(parts), TITLE_PY[day], day in REVIEW) + f'<div class="rows">{rows}</div>' + extra + rft(f'Canopy Reader · Unit 1 · Story {k}', no)
            pages.append(f'<div class="rp">{body}</div>'); no += 1
    return pages

def cover():
    side = lambda k, h: f'<img src="{ROOT_REL}/{KIDS[k]}" style="height:{h}mm;width:auto;filter:drop-shadow(0 .4mm .6mm rgba(0,0,0,.2))">'
    return ('<style>.cqr .qr svg{width:30mm;height:30mm}.cqr .qr{flex-direction:column;gap:1.4mm;font:700 10pt "Baloo 2";text-align:center}.cqr .qr span{text-align:center}</style>'
            '<div class="rp cream" style="align-items:center;text-align:center;gap:3mm;padding-top:11mm">'
            '<div style="font:800 11pt Baloo 2;color:#B8141C;letter-spacing:1.6pt">ANH – TRUNG – KIDS</div>'
            '<div style="font:800 40pt Baloo 2;color:#E3262E;line-height:1">Canopy</div>'
            '<div style="font:800 21pt Baloo 2;color:#3A2A1A;margin-top:-3mm">Reader</div>'
            f'<img class="pic" style="width:132mm;height:57mm;object-fit:cover;border-radius:4mm;border:1mm solid #FFC72C" src="{ROOT_REL}/{pic_path("tai-nguyen/trang/the_gioi_canopy.webp")}">'
            '<div style="font:700 15pt Baloo 2;background:#FFC72C;border-radius:3mm;padding:1.4mm 6mm">Unit 1 · Time &amp; Date 1</div>'
            '<div style="font:500 12.5pt \'Noto Sans CJK SC\'">时间和日期（一） · 七个故事</div>'
            '<div class="py" style="font-size:8.4pt;margin-top:-2mm">Shíjiān hé rìqī (yī) · qī gè gùshi</div>'
            '<div style="display:flex;gap:4mm;align-items:flex-end;justify-content:center;width:132mm">' + side('bong', 52) +
            '<div class="cqr">' + qr('u1-r-all', 'Listen to all the stories', '听所有的故事') + '</div>' + side('leo', 51) + '</div>'
            '<div style="font:400 11pt Andika;display:flex;gap:3mm;align-items:flex-end;width:104mm;margin-top:auto;margin-bottom:2mm">My name: <i style="flex:1;border-bottom:.35mm solid #666;height:6mm"></i></div>'
            '</div>')

def howto(no):
    steps = [('1', 'Look at the picture.', '看一看。', 'Kàn yi kàn.'),
             ('2', 'Scan the code and listen.', '扫一扫，听一听。', 'Sǎo yi sǎo, tīng yi tīng.'),
             ('3', 'Read the story.', '读一读。', 'Dú yi dú.'),
             ('4', 'Tell the story to a friend.', '讲故事。', 'Jiǎng gùshi.')]
    st = ''.join(f'<div class="step"><span class="n">{n}</span><div><div class="e">{E(e)}</div><div class="z">{z}</div><div class="p">{p}</div></div></div>' for n, e, z, p in steps)
    ding = ('<div class="rbox" style="display:flex;align-items:center;gap:3mm"><span style="font:800 17pt Baloo 2;color:#B8141C">Ding!</span>'
            '<div><div class="l" style="margin:0">Next picture.</div><div class="lz" style="margin:0">叮！下一幅图。</div><div class="py" style="font-size:7.6pt">Dīng! Xià yì fú tú.</div></div></div>')
    cast = ('<div class="rbox" style="background:#fff;border-style:solid;border-color:var(--line);display:flex;gap:6mm;align-items:flex-end;justify-content:center;padding-top:3mm">'
            + ''.join(f'<div style="text-align:center"><img src="{ROOT_REL}/{KIDS[k]}" style="height:44mm;width:auto"><div style="font:700 12pt Baloo 2">{n}</div></div>' for k, n in [('bong', 'Bông'), ('leo', 'Leo')]) +
            '</div>')
    body = (f'<div class="rhd"><span class="sn">★</span><div class="tt"><b>How to read</b><span>{zhp('怎么读', 'Zěnme dú')}</span><small>Canopy Reader · Unit 1</small></div></div>'
            f'<div class="rows" style="gap:2.4mm">{st}</div>{ding}{cast}' + rft('Canopy Reader · Unit 1', no))
    return f'<div class="rp">{body}</div>'

def retell(no):
    tiles = ''.join(f'<div class="tile"><img src="{ROOT_REL}/{pic_path(s["panels"][0]["img"])}"><div><b>{k}. {E(tname(s)[0])}</b>'
                    f'<span>{E(tname(s)[1])}<i>{E(tname(s)[2])}</i></span></div></div>' for k, s in enumerate(R, 1))
    tiles += ('<div class="tile"><div class="own"></div><div><b>8. My own story</b>'
              '<span>我自己的故事<i>Wǒ zìjǐ de gùshi</i></span></div></div>')
    bar = ('<div class="rbox" style="display:flex;align-items:center;gap:3mm;padding:2mm 3.4mm"><div><div class="l" style="margin:0">Choose a story. Tell it to a friend.</div>'
           '<div class="lz" style="margin:0">选一个故事，讲给朋友听。</div><div class="py" style="font-size:7.4pt">Xuǎn yí gè gùshi, jiǎng gěi péngyou tīng.</div></div></div>')
    body = (f'<div class="rhd"><span class="sn">★</span><div class="tt"><b>My stories</b><span>{zhp('我的故事', 'Wǒ de gùshi')}</span><small>Canopy Reader · Unit 1</small></div></div>'
            f'{bar}<div class="rgrid">{tiles}</div>' + rft('Canopy Reader · Unit 1', no))
    return f'<div class="rp">{body}</div>'

def readlog(no):
    hdr = ('<tr><th></th><th></th><th>Listen<small>听 tīng</small></th><th>Read<small>读 dú</small></th><th>Tell it<small>讲故事 jiǎng gùshi</small></th></tr>')
    rows = ''.join(f'<tr><td><b style="font:800 12pt Baloo 2;color:#E3262E">{k}</b></td><td><div class="tn">{E(tname(s)[0])}</div><div class="tz">{E(tname(s)[1])}</div><div class="tp">{E(tname(s)[2])}</div></td>'
                   + ''.join(f'<td style="width:15mm">{EMPTY}</td>'.replace('class="tkb"', 'class="tkb"') for _ in range(3)) + '</tr>' for k, s in enumerate(R, 1))
    stars = ('<div class="rbox" style="display:flex;align-items:center;gap:3mm"><div><div class="l" style="margin:0">Colour a star for each story you can tell.</div>'
             '<div class="lz" style="margin:0">会讲的故事，涂一颗星。</div><div class="py" style="font-size:7.4pt">Huì jiǎng de gùshi, tú yì kē xīng.</div></div>'
             '<div style="margin-left:auto;display:flex;gap:1mm;flex-wrap:nowrap;width:60mm;justify-content:flex-end">'
             + ''.join('<svg viewBox="0 0 24 24" style="width:6mm;height:6mm"><path d="M12 2l3 7 7.5.6-5.7 4.9 1.8 7.4L12 17.9 5.4 21.9l1.8-7.4L1.5 9.6 9 9z" fill="#fff" stroke="#c9a227" stroke-width="1.2"/></svg>' for _ in range(TOTAL)) + '</div></div>')
    body = (f'<div class="rhd"><span class="sn">✓</span><div class="tt"><b>My reading log</b><span>{zhp('我的阅读记录', 'Wǒ de yuèdú jìlù')}</span><small>Canopy Reader · Unit 1</small></div></div>'
            f'<table class="log">{hdr}{rows}</table>{stars}' + rft('Canopy Reader · Unit 1', no))
    return f'<div class="rp">{body}</div>'

def back(no):
    return ('<div class="rp cream" style="align-items:center;justify-content:center;text-align:center;gap:5mm">'
            f'<img class="pic" style="width:118mm;height:118mm;object-fit:cover;border-radius:5mm;border:1mm solid #FFC72C" src="{ROOT_REL}/{pic_path("tai-nguyen/canh/u1/w_kids_c.webp")}">'
            '<div style="font:800 26pt Baloo 2;color:#E3262E">Well done!</div><div style="font:500 16pt \'Noto Sans CJK SC\'">你真棒！</div>'
            '<div class="py" style="font-size:9pt">Nǐ zhēn bàng!</div>'
            '<div style="font:400 8pt Andika;color:#999;margin-top:6mm">Canopy Reader · Unit 1 · Time &amp; Date 1 · Anh – Trung – Kids</div></div>')


def xhd(sn, title, zh, py, small, qrcode=None):
    q = qr(qrcode, 'Listen', '听一听') if qrcode else ''
    return (f'<div class="rhd"><span class="sn">{sn}</span><div class="tt"><b>{E(title)}</b><span>{zhp(zh, py)}</span><small>{E(small)}</small></div>{q}</div>')

WORDS = [('Monday', '星期一', 'xīngqīyī', 'DAY:Monday'), ('Friday', '星期五', 'xīngqīwǔ', 'DAY:Friday'), ('weekend', '周末', 'zhōumò', 'weekend'),
         ('January', '一月', 'yīyuè', 'january'), ('October', '十月', 'shíyuè', 'october'), ('calendar', '日历', 'rìlì', 'calendar'),
         ('clock', '钟', 'zhōng', 'clock'), ('year', '年', 'nián', 'year'), ("seven o'clock", '七点', 'qī diǎn', 'seven_o_clock'),
         ("twelve o'clock", '十二点', "shí'èr diǎn", 'twelve_o_clock'), ('what time', '几点', 'jǐ diǎn', 'what_time'),
         ('look at the calendar', '看日历', 'kàn rìlì', 'look_at_the_calendar')]
def words(no):
    import wb_u1
    def pic(k): return wb_u1.DAYPIC[k[4:]] if k.startswith('DAY:') else f'tai-nguyen/cp/tu/{k}.webp'
    cards = ''.join(f'<div class="wc"><div class="wp"><img src="{ROOT_REL}/{pic_path(pic(k))}"></div><b>{E(en)}</b><span>{zh}</span><i>{E(py)}</i></div>' for en, zh, py, k in WORDS)
    body = (xhd('A', 'My words', '我的词语', 'Wǒ de cíyǔ', 'Canopy Reader · Unit 1', 'u1-tu') +
            '<div class="rbox" style="display:flex;align-items:center;gap:3mm;padding:2mm 3.4mm"><div><div class="l" style="margin:0">Say each word. Find it in the stories.</div>'
            '<div class="lz" style="margin:0">说一说，在故事里找一找。</div><div class="py" style="font-size:7.4pt">Shuō yi shuō, zài gùshi lǐ zhǎo yi zhǎo.</div></div></div>'
            f'<div class="wgrid">{cards}</div>' + rft('Canopy Reader · Unit 1', no))
    return f'<div class="rp">{body}</div>'

def draw(no):
    frames = ''.join(f'<div class="df"><span class="dn">{i}</span><div class="dbox"></div>{wrow("", "blank", w=58, h=9)}</div>' for i in range(1, 5))
    body = (xhd('B', 'Draw and tell', '画一画，讲一讲', 'Huà yi huà, jiǎng yi jiǎng', 'Canopy Reader · Unit 1') +
            '<div class="rbox" style="display:flex;align-items:center;gap:3mm;padding:2mm 3.4mm"><div><div class="l" style="margin:0">Draw your favourite story in four pictures. Write a sentence under each.</div>'
            '<div class="lz" style="margin:0">画一画你最喜欢的故事，写一写。</div><div class="py" style="font-size:7.4pt">Huà yi huà nǐ zuì xǐhuan de gùshi, xiě yi xiě.</div></div></div>'
            f'<div class="dgrid">{frames}</div>' + rft('Canopy Reader · Unit 1', no))
    return f'<div class="rp">{body}</div>'

def pages():
    sp = story_pages(3)                    # trang 3.. là trang truyện
    n = 3 + len(sp)
    return [cover(), howto(2)] + sp + [words(n), draw(n + 1), retell(n + 2), readlog(n + 3), back(n + 4)]

# ---------- track nghe ----------
def page_ops(S, day, a, b, ding_each=True):
    from wb_tracks import G
    ops = []
    for i in range(a, b):
        p = S['panels'][i]
        if ding_each: ops.append(('d', 1))
        ops += [('c', p['a_en']), G(0.5)]
        for j, zf in enumerate(zh_audio(day, i, p)):
            ops += ([G(0.2)] if j else []) + [('c', zf)]
        ops.append(G(1.3))
    return ops

def make_tracks():
    from wb_tracks import build, G
    cut_d10()
    allops = []; plain = []
    for k, s in enumerate(R, 1):
        day = s['day']; parts = SPLIT[day]
        for pi, (a, b) in enumerate(parts):
            code = code_of(day, pi, len(parts))
            out, dur = build(code, page_ops(s, day, a, b))
            print(f'{code:10s} {dur:5.1f}s {os.path.getsize(out) / 1024:5.0f} KB')
            allops += page_ops(s, day, a, b) + [G(0.9)]
            plain += page_ops(s, day, a, b, ding_each=False) + [G(0.9)]
    out, dur = build('u1-r-all', allops)
    print(f'u1-r-all   {dur:5.1f}s {os.path.getsize(out) / 1024:5.0f} KB')
    out, dur = build('u1-r-all-plain', plain)
    print(f'u1-r-all-plain {dur:5.1f}s {os.path.getsize(out) / 1024:5.0f} KB')

def track_titles():
    t = {}
    for k, s in enumerate(R, 1):
        parts = SPLIT[s['day']]
        for pi in range(len(parts)):
            t[code_of(s['day'], pi, len(parts))] = f'Reader · Story {k} · {tname(s)[0]}' + (f' · page {pi + 1}/{len(parts)}' if len(parts) > 1 else '')
    t['u1-r-all'] = f'Reader · all {TOTAL} stories (with ding)'
    t['u1-r-all-plain'] = f'Reader · all {TOTAL} stories (plain)'
    return t

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'tracks':
        make_tracks()
    elif len(sys.argv) > 1 and sys.argv[1] == 'titles':
        print(json.dumps(track_titles(), ensure_ascii=False, indent=1))
    else:
        cut_d10()
        pg = pages()
        open(os.path.join(OUT, 'wb_reader_u1.html'), 'w', encoding='utf-8').write(doc(''.join(pg), 'Canopy Reader Unit 1', css='../reader.css'))
        print('đã ghi out/wb_reader_u1.html,', len(pg), 'trang')
