"""Workbook Canopy – MẪU Unit 1 (Time & Date 1), buổi 3–6 = ngày web 5–12.
Chạy: python3 wb_u1.py  → out/wb_u1_con.html (trang của con) + out/wb_u1_co.html (đáp án, tiếng Việt).
Chỉ dùng tranh và giọng đã có trong kho. Không gọi mạng, không dùng khoá."""
import json, os, sys
from wb_lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)

TU = lambda n: f'tai-nguyen/cp/tu/{n}.webp'
SUN = 'tai-nguyen/tranh/sunday.webp'
DAYPIC = {'Monday': TU('monday'), 'Tuesday': TU('tuesday'), 'Wednesday': TU('wednesday'), 'Thursday': TU('thursday'),
          'Friday': TU('friday'), 'Saturday': TU('saturday'), 'Sunday': SUN}
ZHD = {'Monday': ('星期一', 'xīngqīyī'), 'Tuesday': ('星期二', "xīngqī'èr"), 'Wednesday': ('星期三', 'xīngqīsān'),
       'Thursday': ('星期四', 'xīngqīsì'), 'Friday': ('星期五', 'xīngqīwǔ'), 'Saturday': ('星期六', 'xīngqīliù'),
       'Sunday': ('星期天', 'xīngqītiān')}

# ---------- khối bài dùng chung ----------
def write_items(items, size=7.4, picw=20):
    """Look and write: tranh + hàng 4 dòng (chữ xám để tô) + hàng trống."""
    cells = ''
    for pic, word in items:
        cells += (f'<div class="item">{img(pic, picw)}<div style="flex:1;min-width:0">'
                  f'{wrow(word, "trace", w=(54 if os.path.basename(pic).split(".")[0] in STRIPS else 62), size=size)}{wrow("", "blank", w=(54 if os.path.basename(pic).split(".")[0] in STRIPS else 62))}</div></div>')
    return f'<div class="g2">{cells}</div>'

def unscramble(example, items, picw=19, seed0=0):
    """Starters R&W Phần 3: xếp lại chữ cái. example=(pic,word); items=[(pic,word)]"""
    cells = ''
    allitems = [('ex', example)] + [('i', it) for it in items]
    for i, (kind, (pic, word)) in enumerate(allitems):
        letters = scr_boxes(word, 7 + seed0 + i)
        ans = filled_boxes(word) if kind == 'ex' else boxes(len(word.replace(' ', '')))
        lab = '<span class="exm">example</span>' if kind == 'ex' else f'<b style="font:800 10pt Baloo 2;color:#B8141C;margin-right:1mm">{i}</b>'
        cells += (f'<div class="item">{img(pic, picw)}<div style="display:flex;flex-direction:column;gap:1.4mm">'
                  f'<div style="display:flex;align-items:center">{lab}{letters}</div>{ans}</div></div>')
    return f'<div class="g2">{cells}</div>'

def tick_items(example, items, picw=19):
    """Starters R&W Phần 1: nhìn tranh, đọc câu, tick ✓ / ✗."""
    cells = ''
    allitems = [('ex',) + example] + [('i',) + it for it in items]
    for i, it in enumerate(allitems):
        kind, pic, sent, ok = it
        lab = '<span class="exm">example</span>' if kind == 'ex' else f'<b style="font:800 10pt Baloo 2;color:#B8141C;margin-right:1mm">{i}</b>'
        box = tickbox('y' if ok else 'n') if kind == 'ex' else tickbox(None)
        cells += (f'<div class="item">{img(pic, picw)}<div class="sent" style="flex:1">{lab}{E(sent)}</div>{box}</div>')
    return f'<div class="g2">{cells}</div>'

def yesno_items(example, items, picw=19):
    """Starters R&W Phần 2: nhìn tranh, đọc câu, viết yes / no."""
    cells = ''
    allitems = [('ex',) + example] + [('i',) + it for it in items]
    for i, (kind, pic, sent, ok) in enumerate(allitems):
        lab = '<span class="exm">example</span>' if kind == 'ex' else f'<b style="font:800 10pt Baloo 2;color:#B8141C;margin-right:1mm">{i}</b>'
        line = (f'<span style="font:700 11pt Andika;color:#0b6e6a;border-bottom:.3mm solid #444;padding:0 3mm">{"yes" if ok else "no"}</span>'
                if kind == 'ex' else '<span class="gap s" style="min-width:16mm"></span>')
        cells += (f'<div class="item">{img(pic, picw)}<div class="sent" style="flex:1">{lab}{E(sent)}<div style="margin-top:1.4mm">{line}</div></div></div>')
    return f'<div class="g2">{cells}</div>'

def fill_gaps(bank, parts, example_word=None):
    """Starters R&W Phần 4: điền từ trong khung. parts: danh sách chuỗi, '{}' = ô trống đánh số."""
    b = ''.join(f'<span>{E(w)}</span>' for w in bank)
    n = 0; out = []
    for p in parts:
        if p == '{ex}':
            out.append(f'<span class="exm">example</span><u style="font-weight:700;color:#0b6e6a">{E(example_word)}</u>')
        elif p == '{}':
            n += 1; out.append(f'<span class="gap"><b>{n}</b></span>')
        else:
            out.append(E(p))
    return f'<div class="bank">{b}</div><div class="sent" style="line-height:1.9">{"".join(out)}</div>'

def clock_blank(size=22):
    s = [f'<svg viewBox="0 0 100 100" style="width:{size}mm;height:{size}mm" xmlns="http://www.w3.org/2000/svg">',
         '<circle cx="50" cy="50" r="47" fill="#fff" stroke="#8a5a2b" stroke-width="3.2"/>']
    import math
    for h in range(1, 13):
        a = math.radians(h * 30 - 90)
        s.append(f'<text x="{50 + 36*math.cos(a):.1f}" y="{50 + 36*math.sin(a) + 4:.1f}" font-size="12" font-weight="700" font-family="Andika" text-anchor="middle" fill="#3a2a1a">{h}</text>')
    s.append('<circle cx="50" cy="50" r="2.4" fill="#8a5a2b"/></svg>')
    return ''.join(s)

def speech(text, zh=False, small=''):
    return f'<div class="bubble">{text}{("<div class=py>" + small + "</div>") if small else ""}</div>'

# ---------- phiếu tiếng Trung ----------
def zh_trace(chars):
    """chars: [(字, pinyin, nghĩa-Anh)]"""
    rows = ''
    for ch, py, mean in chars:
        rows += (f'<div class="tz"><div class="cl"><div class="big">{ch}</div><div class="py">{py}</div></div>'
                 f'<div style="display:flex;gap:1.3mm">{tzg_row(ch, 2, 3, 15.5)}</div></div>')
    return rows

def zh_match(left, right, picw=11):
    """left=[(pic)], right=[(zh,py)] đã xếp lẫn: nối tranh với chữ."""
    picw = min(picw, 14)
    cells = ''
    for i in range(len(left)):
        zh, py = right[i]
        cells += (f'<div class="c">{img(left[i], picw)}<span class="dot"></span></div>'
                  f'<div class="c r"><span class="dot"></span><div><div class="zhx" style="font:500 13pt Noto Sans CJK SC">{zh}</div><div class="py">{py}</div></div></div>')
    return f'<div class="match">{cells}</div>'

def zh_circle(items, picw=12):
    """items=[(pic,(zhA,pyA),(zhB,pyB))]: khoanh câu đúng với tranh."""
    cells = ''
    for i, (pic, a, b) in enumerate(items, 1):
        opts = ''.join(f'<div class="opt"><b>{l}</b><div><div class="zhx" style="font:500 11pt Noto Sans CJK SC">{z}</div><div class="py">{p}</div></div></div>'
                       for l, (z, p) in zip('AB', (a, b)))
        cells += (f'<div class="it-c" style="align-items:stretch"><div style="display:flex;gap:2mm;align-items:center">'
                  f'<b style="font:800 10pt Baloo 2;color:#B8141C">{i}</b>{img(pic, picw)}</div><div style="display:flex;flex-direction:column;gap:1mm">{opts}</div></div>')
    return f'<div style="display:grid;grid-template-columns:repeat({len(items)},1fr);gap:3mm">{cells}</div>'

def zh_tick(items, picw=12, example=None):
    cells = ''
    allit = ([('ex',) + example] if example else []) + [('i',) + it for it in items]
    k = 0
    for it in allit:
        kind, pic, zh, py, ok = it
        if kind == 'ex':
            lab = '<span class="exm">example</span>'; box = tickbox('y' if ok else 'n')
        else:
            k += 1; lab = f'<b style="font:800 10pt Baloo 2;color:#B8141C;margin-right:1mm">{k}</b>'; box = tickbox(None)
        cells += (f'<div class="item">{img(pic, picw)}<div style="flex:1">{lab}<span class="zhx" style="font:500 11.5pt Noto Sans CJK SC">{zh}</span><div class="py">{py}</div></div>{box}</div>')
    return f'<div class="g2">{cells}</div>'

def zh_write(items, picw=11):
    """items=[(pic, trước, sau, pyCâu)] – ô trống ở giữa để viết số."""
    cells = ''
    for i, (pic, pre, post, py) in enumerate(items, 1):
        cells += (f'<div class="it-c" style="align-items:flex-start"><div style="display:flex;gap:2mm;align-items:center">'
                  f'<b style="font:800 10pt Baloo 2;color:#B8141C">{i}</b>{img(pic, picw)}</div>'
                  f'<div class="zhx" style="font:500 12pt Noto Sans CJK SC;white-space:nowrap">{pre}<span style="display:inline-block;width:9mm;height:9mm;border:.35mm solid #c0392b;vertical-align:middle;margin:0 .6mm;background:#fff"></span>{post}</div>'
                  f'<div class="py">{py}</div></div>')
    return f'<div style="display:grid;grid-template-columns:repeat({len(items)},1fr);gap:3mm">{cells}</div>'

def zh_speak(pairs):
    """pairs=[(zh, py)] khung bong bóng nói."""
    b = ''.join(f'<div style="flex:1">{speech(zh, True, py)}</div>' for zh, py in pairs)
    return f'<div style="display:flex;gap:3mm">{b}</div>'

# ===================== BUỔI 3 =====================
def b3_en():
    q = qr('u1-b3-tu', 'Listen', '听一听')
    e1 = ex(1, 'Look and write.', write_items([(DAYPIC['Monday'], 'Monday'), (DAYPIC['Wednesday'], 'Wednesday'),
                                                (DAYPIC['Friday'], 'Friday'), (DAYPIC['Sunday'], 'Sunday')]),
            sub='Trace the word. Then write it.')
    e2 = ex(2, 'Look at the letters. Write the words.',
            unscramble((TU('pool'), 'pool'), [(TU('beach'), 'beach'), (TU('shell'), 'shell'), (TU('weekend'), 'weekend')], 18))
    e3 = ex(3, 'Look and read. Put a tick (✓) or a cross (✗) in the box.',
            tick_items((DAYPIC['Tuesday'], "It's Tuesday.", True),
                       [(TU('beach'), "It's a beach.", True), (TU('pool'), "It's a shell.", False),
                        (TU('weekend'), "It's the weekend.", True)], 18))
    e4 = ex(4, 'Read the story. Choose a word from the box.',
            fill_gaps(['weekend', 'beach', 'shells', 'Sunday', 'pool', 'Monday'],
                      ["It's Saturday! It's the ", '{}', ". No lessons today! I play on the ", '{}',
                       " and find ", '{}', " in the sand. On ", '{}', ", I play by the ", '{}', "."]))
    e5 = ex(5, 'Write about you.',
            narrow('<div class="sent" style="margin-bottom:.4mm">What day is it today? It\'s</div>' + wrow('', 'blank', w=170, h=11.2) +
                   '<div class="sent" style="margin:.8mm 0 .4mm">My favourite day is</div>' + wrow('', 'blank', w=170, h=11.2)),
            flex=True, deco=sticker('bong', 37))
    return page(e1 + e2 + e3 + e4 + e5, 'Days of the week', 'Monday – Sunday · weekend · beach · pool', 3, qr_html=q, foot='Session 3 · English')

def b3_zh():
    q = qr('u1-b3-tu', 'Listen', '听一听')
    e1 = ex(1, '描一描，写一写。', zh_trace([('星', 'xīng', ''), ('期', 'qī', ''), ('天', 'tiān', '')]),
            sub='Miáo yi miáo, xiě yi xiě. · Trace and write.', deco=sticker('xiaomei', 40))
    e2 = ex(2, '连一连。', zh_match([DAYPIC['Monday'], DAYPIC['Wednesday'], DAYPIC['Friday'], DAYPIC['Saturday']],
                                [('星期五', 'xīngqīwǔ'), ('星期一', 'xīngqīyī'), ('星期六', 'xīngqīliù'), ('星期三', 'xīngqīsān')], 14),
            sub='Lián yi lián. · Match.')
    e3 = ex(3, '看图，选一选。', zh_circle([
        (DAYPIC['Tuesday'], ('今天星期二。', 'Jīntiān xīngqī\'èr.'), ('今天星期三。', 'Jīntiān xīngqīsān.')),
        (DAYPIC['Thursday'], ('今天星期五。', 'Jīntiān xīngqīwǔ.'), ('今天星期四。', 'Jīntiān xīngqīsì.')),
        (SUN, ('今天星期六。', 'Jīntiān xīngqīliù.'), ('今天星期天。', 'Jīntiān xīngqītiān.'))]),
        sub='Kàn tú, xuǎn yi xuǎn. · Look and circle the right sentence.')
    e4 = ex(4, '写一写。', zh_write([
        (DAYPIC['Tuesday'], '今天星期', '。', 'Jīntiān xīngqī…'),
        (DAYPIC['Thursday'], '今天星期', '。', 'Jīntiān xīngqī…'),
        (DAYPIC['Friday'], '今天星期', '。', 'Jīntiān xīngqī…'),
        (DAYPIC['Saturday'], '今天星期', '。', 'Jīntiān xīngqī…')]),
        sub='Xiě yi xiě. · Write 二 三 四 五 六 in the box.')
    e5 = ex(5, '说一说。', zh_speak([('今天星期几？', 'Jīntiān xīngqī jǐ?'), ('今天星期＿＿。', 'Jīntiān xīngqī …')]),
            sub='Shuō yi shuō. · Ask and answer with your partner.', flex=True)
    return page(e1 + e2 + e3 + e4 + e5, '星期 · Days of the week', 'xīngqī · 星期一 … 星期天', 3, zh=True, qr_html=q, foot='Session 3 · 中文')

# ===================== BUỔI 4 =====================
def b4_en():
    q = qr('u1-b4-tu', 'Listen', '听一听')
    e1 = ex(1, 'Look and write.', write_items([(TU('january'), 'January'), (TU('march'), 'March'), (TU('june'), 'June'),
                                                (TU('october'), 'October')], 8.6), sub='Trace the word. Then write it.')
    e2 = ex(2, 'Look at the letters. Write the words.',
            unscramble((TU('clock'), 'clock'), [(TU('calendar'), 'calendar'), (TU('month'), 'month'), (TU('year'), 'year')], 18, seed0=20))
    e3 = ex(3, 'Look and read. Put a tick (✓) or a cross (✗) in the box.',
            tick_items((TU('june'), "It's June.", True),
                       [(TU('clock'), "It's a clock.", True), (TU('calendar'), "It's a clock.", False),
                        (TU('october'), "It's March.", False)], 18))
    e4 = ex(4, 'Read the story. Choose a word from the box.',
            fill_gaps(['calendar', 'month', 'October', 'year', 'twelve', 'clock'],
                      ["Look at the ", '{}', "! It's Monday now. What ", '{}', " is it? It's ", '{}', ". How many months in a ", '{}', "? ", '{}', " months!"]),
            sub='')
    e5 = ex(5, 'Write about you.',
            narrow('<div class="sent" style="margin-bottom:1mm">My birthday is in</div>' + wrow('', 'blank', w=170, h=11) +
                   '<div class="draw" style="height:17mm;margin-top:1.4mm">Draw your birthday.</div>'), flex=True, deco=sticker('leo', 33))
    return page(e1 + e2 + e3 + e4 + e5, 'Months of the year', 'January · March · June · October · December', 4, qr_html=q, foot='Session 4 · English')

def b4_zh():
    q = qr('u1-b4-tu', 'Listen', '听一听')
    e1 = ex(1, '描一描，写一写。', zh_trace([('月', 'yuè', ''), ('年', 'nián', ''), ('日', 'rì', '')]),
            sub='Miáo yi miáo, xiě yi xiě. · Trace and write.', deco=sticker('anna', 40))
    e2 = ex(2, '连一连。', zh_match([TU('january'), TU('june'), TU('october')],
                                [('十月', 'shíyuè'), ('一月', 'yīyuè'), ('六月', 'liùyuè')], 14),
            sub='Lián yi lián. · Match.')
    e3 = ex(3, '看图，选一选。', zh_circle([
        (TU('december'), ('现在是十二月。', 'Xiànzài shì shí\'èr yuè.'), ('现在是一月。', 'Xiànzài shì yī yuè.')),
        (TU('march'), ('现在是十月。', 'Xiànzài shì shí yuè.'), ('现在是三月。', 'Xiànzài shì sān yuè.')),
        (TU('june'), ('现在是六月。', 'Xiànzài shì liù yuè.'), ('现在是三月。', 'Xiànzài shì sān yuè.'))]),
        sub='Kàn tú, xuǎn yi xuǎn. · Look and circle the right sentence.')
    e4 = ex(4, '写一写。', zh_write([
        (TU('january'), '现在是', '月。', 'Xiànzài shì … yuè.'),
        (TU('march'), '现在是', '月。', 'Xiànzài shì … yuè.'),
        (TU('june'), '现在是', '月。', 'Xiànzài shì … yuè.'),
        (TU('october'), '现在是', '月。', 'Xiànzài shì … yuè.')]),
        sub='Xiě yi xiě. · Write 一 三 六 十 in the box.')
    e5 = ex(5, '说一说。', zh_speak([('现在是几月？', 'Xiànzài shì jǐ yuè?'), ('我的生日是＿＿月。', 'Wǒ de shēngrì shì … yuè.')]),
            sub='Shuō yi shuō. · Ask and answer with your partner.', flex=True)
    return page(e1 + e2 + e3 + e4 + e5, '月 · Months of the year', 'yuè · 一月 … 十二月', 4, zh=True, qr_html=q, foot='Session 4 · 中文')

# ===================== BUỔI 5 =====================
def b5_en():
    q = qr('u1-b5-tu', 'Listen', '听一听')
    e1 = ex(1, 'Look and write.', write_items([(TU('seven_o_clock'), "seven o'clock"), (TU('twelve_o_clock'), "twelve o'clock"),
                                                (TU('one_o_clock'), "one o'clock"), (TU('two_o_clock'), "two o'clock")], 7.6, 22),
            sub='Trace the words. Then write them.')
    # Starters Nghe phần 2: nghe và viết số
    rows = ''
    items = [('ex', TU('what_time'), "It's", "o'clock.", '7'), ('i', TU('what_time'), 'Now it\'s', "o'clock.", ''),
             ('i', 'tai-nguyen/tranh/cake.webp', 'Cake time: at', "o'clock.", ''), ('i', TU('clock'), "It's not two o'clock. It's", "o'clock.", ''),
             ('i', TU('year'), 'A year has', 'months.', ''), ('i', TU('time'), 'Wait', 'minutes.', '')]
    k = 0
    for kind, pic, pre, post, ans in items:
        if kind == 'ex':
            lab = '<span class="exm">example</span>'; blank = f'<span class="gap s" style="min-width:11mm;text-align:center;font:700 11pt Andika;color:#0b6e6a">{ans}</span>'
        else:
            k += 1; lab = f'<b style="font:800 10pt Baloo 2;color:#B8141C;margin-right:1mm">{k}</b>'; blank = '<span class="gap s" style="min-width:11mm"></span>'
        rows += f'<div class="item">{img(pic, 17)}<div class="sent">{lab}{E(pre)} {blank} {E(post)}</div></div>'
    e2 = ex(2, 'Listen and write a number.', f'<div class="g2">{rows}</div>',
            sub='There is one example. You hear each one two times.', qr_html=qr('u1-b5-nghe', 'Listen', '听一听', 'Part 2'))
    e3 = ex(3, 'Look and read. Write yes or no.',
            yesno_items((TU('twelve_o_clock'), "It's twelve o'clock.", True),
                        [(TU('seven_o_clock'), "It's seven o'clock.", True), (TU('two_o_clock'), "It's one o'clock.", False),
                         (TU('one_o_clock'), "It's one o'clock.", True)], 18))
    hands = ''
    for t in ["seven o'clock", "one o'clock", "two o'clock"]:
        hands += f'<div class="it-c">{clock_blank(25)}<div class="sent" style="font-size:10pt">It\'s {t}.</div></div>'
    e4 = ex(4, 'Read and draw the hands.', f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3mm">{hands}</div>', flex=True)
    return page(e1 + e2 + e3 + e4, "What time is it?", "o'clock · what time · minutes", 5, qr_html=q, foot='Session 5 · English')

def b5_zh():
    q = qr('u1-b5-tu', 'Listen', '听一听')
    e1 = ex(1, '描一描，写一写。', zh_trace([('点', 'diǎn', ''), ('钟', 'zhōng', '')]), sub='Miáo yi miáo, xiě yi xiě. · Trace and write.', deco=sticker('leo', 34))
    e2 = ex(2, '连一连。', zh_match([TU('seven_o_clock'), TU('twelve_o_clock'), TU('two_o_clock')],
                                [('两点', 'liǎng diǎn'), ('七点', 'qī diǎn'), ('十二点', 'shí\'èr diǎn')], 14),
            sub='Lián yi lián. · Match.')
    e3 = ex(3, '听一听，对的画 ✓，错的画 ✗。',
            zh_tick([(TU('twelve_o_clock'), '十二点', 'shí\'èr diǎn', True), (TU('two_o_clock'), '一点钟', 'yì diǎn zhōng', False),
                     (TU('seven_o_clock'), '两点', 'liǎng diǎn', False), (TU('one_o_clock'), '一点钟', 'yì diǎn zhōng', True),
                     (DAYPIC['Tuesday'], '星期三', 'xīngqīsān', False)], 12, example=(TU('seven_o_clock'), '七点', 'qī diǎn', True)),
            sub='Tīng yi tīng, duì de huà ✓, cuò de huà ✗. · Listen. Tick ✓ or cross ✗.',
            qr_html=qr('u1-b5-yct', 'Listen', '听一听', 'YCT 2'))
    e4 = ex(4, '写一写。', zh_write([(TU('seven_o_clock'), '现在', '点。', 'Xiànzài … diǎn.'),
                                      (TU('twelve_o_clock'), '现在', '点。', 'Xiànzài … diǎn.'),
                                      (TU('one_o_clock'), '现在', '点。', 'Xiànzài … diǎn.')], 16),
            sub='Xiě yi xiě. · Write 七 十二 一 in the box.')
    e5 = ex(5, '说一说。', zh_speak([('现在几点？', 'Xiànzài jǐ diǎn?'), ('现在＿＿点。', 'Xiànzài … diǎn.')]),
            sub='Shuō yi shuō. · Ask and answer with your partner.', flex=True)
    return page(e1 + e2 + e3 + e4 + e5, '点 · What time is it?', 'diǎn · 七点 · 十二点 · 两点', 5, zh=True, qr_html=q, foot='Session 5 · 中文')

# ===================== BUỔI 6 =====================
def b6_en():
    q = qr('u1-b6-tu', 'Listen', '听一听')
    e1 = ex(1, 'Look at the letters. Write the words.',
            unscramble((TU('year'), 'year'), [(TU('weekend'), 'weekend'), (TU('calendar'), 'calendar'), (TU('minutes'), 'minutes')], 18, seed0=40),
            sub='Starters · Reading & Writing · Part 3')
    e2 = ex(2, 'Look and read. Write yes or no.',
            yesno_items((TU('calendar'), 'She is looking at a calendar.', True),
                        [(TU('seven_o_clock'), "It's seven o'clock.", True), (TU('two_o_clock'), "It's one o'clock.", False),
                         (TU('june'), "It's June.", True), (TU('look_at_the_calendar'), 'The boy is looking at a clock.', False),
                         (TU('friday'), "It's Friday.", True)], 18),
            sub='Starters · Reading & Writing · Part 2')
    qa = [("What day is it today?", "It's Monday."), ("What month is it?", "It's October."),
          ("What time is it?", "It's seven o'clock."), ("How many months?", "Twelve months!")]
    ans_order = [2, 0, 3, 1]  # thứ tự cột phải đã xếp lẫn
    mrows = ''
    for i, (qq, _) in enumerate(qa):
        aa = qa[ans_order[i]][1]
        mrows += (f'<div class="c" style="min-height:9mm;justify-content:flex-end"><div class="sent">{E(qq)}</div><span class="dot"></span></div>'
                  f'<div class="c r" style="min-height:9mm"><span class="dot"></span><div class="sent">{E(aa)}</div></div>')
    e3 = ex(3, 'Read and match.', f'<div class="match" style="column-gap:26mm">{mrows}</div>')
    e4 = ex(4, 'Write about you.',
            narrow('<div class="sent">What day is it today? It\'s</div>' + wrow('', 'blank', w=170, h=11) +
                   '<div class="sent">What month is it? It\'s</div>' + wrow('', 'blank', w=170, h=11) +
                   '<div class="sent">What time is it? It\'s</div>' + wrow('', 'blank', w=170, h=11)), flex=True, deco=sticker('xiaomei', 44))
    return page(e1 + e2 + e3 + e4, 'Review · Time & Date 1', 'days · months · time', 6, qr_html=q, foot='Session 6 · English')

def b6_zh():
    q = qr('u1-b6-tu', 'Listen', '听一听')
    e1 = ex(1, '描一描，写一写。', zh_trace([('几', 'jǐ', ''), ('今', 'jīn', ''), ('在', 'zài', '')]), sub='Miáo yi miáo, xiě yi xiě. · Trace and write.', deco=sticker('bong', 40))
    qa = [('今天星期几？', 'Jīntiān xīngqī jǐ?', '今天星期一。', 'Jīntiān xīngqīyī.'),
          ('现在是几月？', 'Xiànzài shì jǐ yuè?', '现在是十月。', 'Xiànzài shì shí yuè.'),
          ('现在几点？', 'Xiànzài jǐ diǎn?', '现在七点。', 'Xiànzài qī diǎn.'),
          ('今天星期一吗？', 'Jīntiān xīngqīyī ma?', '对！', 'Duì!')]
    order = [2, 0, 3, 1]
    mrows = ''
    for i, q_ in enumerate(qa):
        a_ = qa[order[i]]
        mrows += (f'<div class="c" style="min-height:11mm;justify-content:flex-end"><div style="text-align:right"><div class="zhx" style="font:500 12pt Noto Sans CJK SC">{q_[0]}</div><div class="py">{q_[1]}</div></div><span class="dot"></span></div>'
                  f'<div class="c r" style="min-height:11mm"><span class="dot"></span><div><div class="zhx" style="font:500 12pt Noto Sans CJK SC">{a_[2]}</div><div class="py">{a_[3]}</div></div></div>')
    e2 = ex(2, '连一连。', f'<div class="match" style="column-gap:26mm">{mrows}</div>', sub='Lián yi lián. · Match the question and the answer.')
    e3 = ex(3, '看图，对的画 ✓，错的画 ✗。',
            zh_tick([(DAYPIC['Friday'], '今天星期五。', 'Jīntiān xīngqīwǔ.', True), (TU('two_o_clock'), '现在七点。', 'Xiànzài qī diǎn.', False),
                     (TU('december'), '现在是十二月。', 'Xiànzài shì shí\'èr yuè.', True), (TU('look_at_the_calendar'), '你看钟。', 'Nǐ kàn zhōng.', False)],
                    12, example=(TU('one_o_clock'), '现在不是两点，是一点。', 'Xiànzài bú shì liǎng diǎn, shì yì diǎn.', True)),
            sub='Kàn tú, duì de huà ✓, cuò de huà ✗. · Look and read. Tick ✓ or cross ✗.')
    pics = [(DAYPIC['Saturday'], '今天星期六。', 'Jīntiān xīngqīliù.'), (TU('two_o_clock'), '现在两点。', 'Xiànzài liǎng diǎn.'),
            (TU('look_at_the_calendar'), '你看日历。', 'Nǐ kàn rìlì.'), (TU('june'), '我的生日是六月。', 'Wǒ de shēngrì shì liùyuè.')]
    cells = ''.join(f'<div class="it-c" style="align-items:stretch;text-align:center"><div style="height:27mm;display:flex;align-items:center;justify-content:center">{img(p, 17 if os.path.basename(p).split(".")[0] in STRIPS else 26)}</div><div class="zhx" style="font:500 11pt Noto Sans CJK SC">{z}</div><div class="py">{py}</div></div>' for p, z, py in pics)
    e4 = ex(4, '看图，听一听，说一说。', f'<div class="g4">{cells}</div>',
            sub='Kàn tú, tīng yi tīng, shuō yi shuō. · Look, listen and say.', qr_html=qr('u1-b6-noi', 'Listen', '听一听', '口试 1'), flex=True)
    return page(e1 + e2 + e3 + e4, '复习 · Review', 'fùxí · 星期 · 月 · 点', 6, zh=True, qr_html=q, foot='Session 6 · 中文')

# ===================== Bìa, mở unit, Check-up =====================
def cover():
    return (f'<div class="page cream" style="align-items:center;justify-content:flex-start;text-align:center;gap:6mm;padding-top:16mm">'
            f'<div style="font:800 15pt Baloo 2;color:#B8141C;letter-spacing:2pt">ANH – TRUNG – KIDS</div>'
            f'<div style="font:800 54pt Baloo 2;color:#E3262E;line-height:1">Canopy</div>'
            f'<div style="font:800 24pt Baloo 2;color:#3A2A1A;margin-top:-4mm">Workbook</div>'
            f'<img class="pic" style="width:176mm;height:98mm;object-fit:cover;border-radius:5mm;border:1.2mm solid #FFC72C" src="{ROOT_REL}/tai-nguyen/trang/the_gioi_canopy.webp">'
            f'<div style="font:700 20pt Baloo 2;background:#FFC72C;border-radius:4mm;padding:2mm 8mm">Unit 1 · Time &amp; Date 1</div>'
            f'<div style="font:500 16pt \'Noto Sans CJK SC\'">时间和日期（一）</div>'
            f'<div style="margin-top:8mm;font:400 13pt Andika;display:flex;flex-direction:column;gap:5mm;width:130mm">'
            f'<div style="display:flex;gap:3mm;align-items:flex-end">My name: <i style="flex:1;border-bottom:.4mm solid #666;height:7mm"></i></div>'
            f'<div style="display:flex;gap:3mm;align-items:flex-end">My class: <i style="flex:1;border-bottom:.4mm solid #666;height:7mm"></i></div></div>'
            f'<div style="position:absolute;left:0;right:0;bottom:19mm;display:flex;justify-content:center;align-items:flex-end;gap:6mm">'
            + ''.join(f'<img class="stk" src="{ROOT_REL}/{KIDS[k]}" style="height:{h}mm;width:auto;filter:drop-shadow(0 .5mm .8mm rgba(0,0,0,.2))">'
                      for k, h in [('thay', 62), ('leo', 56), ('xiaomei', 54), ('anna', 54), ('bong', 56)]) + '</div>'
            f'<div style="margin-top:auto;font:400 8pt Andika;color:#aaa">Sample pages · Sessions 3–6</div></div>')

def opener():
    words = [('Monday', '星期一', 'xīngqīyī', DAYPIC['Monday']), ('Friday', '星期五', 'xīngqīwǔ', DAYPIC['Friday']),
             ('weekend', '周末', 'zhōumò', TU('weekend')), ('January', '一月', 'yīyuè', TU('january')),
             ('October', '十月', 'shíyuè', TU('october')), ('calendar', '日历', 'rìlì', TU('calendar')),
             ('clock', '钟', 'zhōng', TU('clock')), ('year', '年', 'nián', TU('year')),
             ("seven o'clock", '七点', 'qī diǎn', TU('seven_o_clock')), ("twelve o'clock", '十二点', "shí'èr diǎn", TU('twelve_o_clock')),
             ('what time', '几点', 'jǐ diǎn', TU('what_time')), ('look at the calendar', '看日历', 'kàn rìlì', TU('look_at_the_calendar'))]
    cells = ''.join(f'<div class="it-c" style="text-align:center">{img(p, 22 if os.path.basename(p).split('.')[0] in STRIPS else 29)}<div style="font:700 10.5pt Andika">{E(en)}</div>'
                    f'<div class="zhx" style="font:500 11pt Noto Sans CJK SC">{zh}</div><div class="py">{py}</div></div>' for en, zh, py, p in words)
    cando = [("I can say the days of the week.", "我会说星期。", "Wǒ huì shuō xīngqī."),
             ("I can say the months.", "我会说月份。", "Wǒ huì shuō yuèfèn."),
             ("I can say the time: seven o'clock.", "我会说时间。", "Wǒ huì shuō shíjiān."),
             ("I can read and write about the days, months and time.", "我会读，也会写。", "Wǒ huì dú, yě huì xiě.")]
    cd = ''.join(f'<div class="item" style="margin-bottom:2.2mm">{EMPTY}<div><div style="font:400 11pt Andika">{E(a)}</div>'
                 f'<div class="zhx" style="font:500 10pt Noto Sans CJK SC">{b}</div><div class="py">{c}</div></div></div>'.replace('class="tkb"', 'class="tkb" style="width:8mm;height:8mm;flex:none"') for a, b, c in cando)
    body = (ex('★', 'Unit 1 · I can…', cd, sub='Tick the box when you can do it.',
               deco=f'<img class="pic" src="{ROOT_REL}/tai-nguyen/canh/u1/w_kids_c.webp" style="position:absolute;right:4mm;top:11mm;width:56mm;height:43mm;border-radius:3mm;border:.8mm solid #FFC72C">') +
            ex('♪', 'My words', f'<div class="g4" style="grid-template-columns:repeat(4,1fr);gap:3mm 2mm">{cells}</div>',
               qr_html=qr('u1-tu', 'Listen', '听一听', 'all words'), flex=True))
    return page(body, 'Time & Date 1', '时间和日期（一）· Unit 1', 1, qr_html='', foot='Unit opener')

def check_up():
    def score():
        return '<div class="sc">' + ''.join(f'<i>{s}</i>' for s in '012') + '</div>'
    def row(n, label, body, zh=False):
        return (f'<div class="ex" style="display:flex;gap:3mm;align-items:center"><span class="n" style="flex:none;width:6mm;height:6mm;border-radius:50%;background:#E3262E;color:#fff;font:800 10pt Baloo 2;display:flex;align-items:center;justify-content:center">{n}</span>'
                f'<div style="flex:1">{body}</div>{score()}</div>')
    r = ''
    r += row(1, '', '<div class="sent"><b>Listen and write the day.</b></div>' + wrow('', 'blank', w=120, h=11))
    r += row(2, '', '<div class="sent"><b>Listen and write the month.</b></div>' + wrow('', 'blank', w=120, h=11))
    r += row(3, '', f'<div class="item">{img(TU("two_o_clock"), 16)}<div class="sent">What time is it?<br>It\'s <span class="gap s"></span> o\'clock.</div></div>')
    r += row(4, '', f'<div class="item">{img(DAYPIC["Friday"], 16)}<div class="sent">What day is it?<br>It\'s <span class="gap"></span>.</div></div>')
    r += row(5, '', f'<div class="item">{img(DAYPIC["Wednesday"], 16)}<div class="zhx" style="font:500 12pt Noto Sans CJK SC">今天星期<span style="display:inline-block;width:9mm;height:9mm;border:.35mm solid #c0392b;vertical-align:middle;margin:0 .6mm"></span>。<div class="py">Jīntiān xīngqī…</div></div></div>')
    r += row(6, '', f'<div class="item">{img(TU("seven_o_clock"), 16)}<div class="zhx" style="font:500 12pt Noto Sans CJK SC">现在<span style="display:inline-block;width:9mm;height:9mm;border:.35mm solid #c0392b;vertical-align:middle;margin:0 .6mm"></span>点。<div class="py">Xiànzài … diǎn.</div></div></div>')
    r += row(7, '', f'<div class="item">{img(TU("june"), 16)}<div class="zhx" style="font:500 12pt Noto Sans CJK SC">现在是<span style="display:inline-block;width:9mm;height:9mm;border:.35mm solid #c0392b;vertical-align:middle;margin:0 .6mm"></span>月。<div class="py">Xiànzài shì … yuè.</div></div></div>')
    r += row(8, '', '<div class="item"><div style="flex:1"><div class="sent"><b>Read aloud. 读一读。</b></div><div class="zhx" style="font:500 13pt Noto Sans CJK SC">现在是十月。</div><div class="py">Xiànzài shì shíyuè.</div></div></div>')
    tot = ('<div class="ex" style="display:flex;align-items:center;gap:4mm"><div class="sent"><b>Total</b></div>'
           '<i style="width:24mm;border-bottom:.4mm solid #444;height:8mm;display:block"></i><div class="sent">/ 16</div>'
           '<div style="margin-left:auto;display:flex;gap:1.5mm">' + ''.join(f'<svg class="star" viewBox="0 0 24 24"><path d="M12 2l3 7 7.5.6-5.7 4.9 1.8 7.4L12 17.9 5.4 21.9l1.8-7.4L1.5 9.6 9 9z" fill="#fff" stroke="#c9a227" stroke-width="1.2"/></svg>' for _ in range(3)) +
           '</div></div>')
    hint = ('<div class="sent" style="font-size:8.5pt;color:#7A6A58">Swap books with your partner. Your partner marks each answer: '
            '2 = all correct · 1 = nearly · 0 = not yet.</div>')
    body = hint + r + tot
    return page(body, 'Check-up 1 · Unit 1', 'Time & Date 1 · 时间和日期（一）', '✓', qr_html=qr('u1-check', 'Listen', '听一听', 'Check-up'), foot='Check-up')

def check_key():
    body = ('<div class="vi"><h2>Partner key · Check-up 1 · Unit 1</h2>'
            '<table><tr><th>#</th><th>Answer</th></tr>'
            '<tr><td>1</td><td class="key">Saturday</td></tr><tr><td>2</td><td class="key">October</td></tr>'
            '<tr><td>3</td><td class="key">two (It\'s two o\'clock.)</td></tr><tr><td>4</td><td class="key">Friday</td></tr>'
            '<tr><td>5</td><td class="key">三 (今天星期三。)</td></tr><tr><td>6</td><td class="key">七 (现在七点。)</td></tr>'
            '<tr><td>7</td><td class="key">六 (现在是六月。)</td></tr><tr><td>8</td><td class="key">现在是十月。 Xiànzài shì shíyuè.</td></tr></table>'
            '<h3>Score each answer</h3><table><tr><td><b>2</b></td><td>All correct (spelling too)</td></tr>'
            '<tr><td><b>1</b></td><td>Nearly correct – one small mistake</td></tr><tr><td><b>0</b></td><td>Not yet – try again next time</td></tr></table>'
            '<h3>Stars</h3><table><tr><td>14–16</td><td>★★★</td></tr><tr><td>10–13</td><td>★★</td></tr><tr><td>0–9</td><td>★ (practise and try again)</td></tr></table></div>')
    return page(body, 'Partner key', 'Check-up 1 · Unit 1', '✓', foot='Cut or fold – for your partner only')


# ===================== Trang truyện tranh (mỗi buổi 1 trang) =====================
STORY_DIR = 'cong-cu/workbook/story'
STORY_T = json.load(open(os.path.join(HERE, 'story', 'story_text.json'), encoding='utf-8'))
# buổi -> [(ô tranh, cảnh truyện web 'ngày.cảnh')]; chữ lấy từ web, đã thay Xiaomei -> Leo theo lời Anh
STORY = {3: [('A1', '5.1'), ('A2', '5.2'), ('A4', '6.1'), ('A6', '6.3')],
         4: [('A9', '7.1'), ('B3', '7.4'), ('B4', '7.5'), ('R5', '8.2')],
         5: [('R3', '9.1'), ('R2', '9.2'), ('R4', '9.3'), ('C3', '9.4')],
         6: [('R1', '12.2'), ('R5', '12.3'), ('R7', '12.7'), ('R4', '12.8')]}
STORY_TITLE = {3: ('Monday Morning · The Weekend', '星期一的早晨 · 周末'), 4: ('Twelve Months · Look at the Calendar', '十二个月 · 看日历'),
               5: ('Tick-Tock', '嘀嗒嘀嗒'), 6: ('What Day Is It?', '今天星期几？')}

def story_page(sess):
    panels = ''
    for i, (cell, key) in enumerate(STORY[sess], 1):
        t = STORY_T[key]
        panels += (f'<div class="sp"><span class="spn">{i}</span>'
                   f'<img class="spi" src="{ROOT_REL}/{pic_path(f"{STORY_DIR}/{cell}.webp")}">'
                   f'<div class="spe">{E(t["en"])}</div><div class="spz zhx">{E(t["zh"])}</div><div class="py">{E(t["py"])}</div></div>')
    en_t, zh_t = STORY_TITLE[sess]
    css = ('<style>.sgrid{display:grid;grid-template-columns:1fr 1fr;gap:5mm 5mm;flex:none}'
           '.sp{position:relative;border:.4mm solid var(--line);border-radius:3mm;background:#fff;padding:2.4mm 2.4mm 2.2mm;display:flex;flex-direction:column;align-items:center;gap:1.2mm}'
           '.spi{width:82mm;height:82mm;object-fit:cover;border-radius:2.2mm;border:.7mm solid var(--yel)}'
           '.spn{position:absolute;left:1.6mm;top:1.6mm;z-index:2;width:7mm;height:7mm;border-radius:50%;background:var(--red);color:#fff;font:800 11pt "Baloo 2";display:flex;align-items:center;justify-content:center}'
           '.spe{font:700 11.2pt Andika;line-height:1.2;text-align:left;width:100%;min-height:10mm}'
           '.spz{font-weight:500;font-size:11pt;line-height:1.25;width:100%;text-align:left}'
           '.sp .py{width:100%;text-align:left;min-height:7mm}</style>')
    bar = ('<div class="ex" style="display:flex;align-items:center;gap:3mm;background:var(--yel-s);border-color:var(--yel)">'
           '<div style="font:700 10.5pt Andika">Point and say. Then tell the story to a friend.</div>'
           '<div class="zhx" style="font:500 10pt Noto Sans CJK SC;margin-left:auto;text-align:right">指一指，说一说。<div class="py">Zhǐ yi zhǐ, shuō yi shuō.</div></div></div>')
    return page(css + f'<div class="sgrid">{panels}</div>' + bar, 'Story time', f'{en_t} · {zh_t}', sess, foot=f'Session {sess} · Story', cream=False)

def pages_con():
    return [cover(), opener(), story_page(3), b3_en(), b3_zh(), story_page(4), b4_en(), b4_zh(), story_page(5), b5_en(), b5_zh(), story_page(6), b6_en(), b6_zh(), check_up(), check_key()]

if __name__ == '__main__':
    open(os.path.join(OUT, 'wb_u1_con.html'), 'w', encoding='utf-8').write(doc(''.join(pages_con()), 'Canopy Workbook Unit 1 (sample)'))
    print('đã ghi out/wb_u1_con.html')
