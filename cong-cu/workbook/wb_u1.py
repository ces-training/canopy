"""Workbook Canopy – MẪU Unit 1 (Time & Date 1), buổi 3–6 = ngày web 5–12.
Chạy: python3 wb_u1.py  → out/wb_u1_con.html (20 trang của con); bản của cô (đáp án, tiếng Việt): python3 wb_u1_co.py.
Chỉ dùng tranh và giọng đã có trong kho. Không gọi mạng, không dùng khoá."""
import json, os, sys
from wb_lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)

from wb_zh import TU, SUN, DAYPIC, ZHD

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

# Các trang tiếng Trung (2 trang mỗi buổi) nằm ở wb_zh.py (dữ liệu) và wb_zh_pages.py (dựng trang).

# ===================== Bìa, mở unit, Check-up =====================
def cover():
    return (f'<div class="page cream" style="align-items:center;justify-content:flex-start;text-align:center;gap:4.5mm;padding-top:15mm">'
            f'<div style="font:800 15pt Baloo 2;color:#B8141C;letter-spacing:2pt">ANH – TRUNG – KIDS</div>'
            f'<div style="font:800 54pt Baloo 2;color:#E3262E;line-height:1">Canopy</div>'
            f'<div style="font:800 24pt Baloo 2;color:#3A2A1A;margin-top:-4mm">Workbook</div>'
            f'<img class="pic" style="width:176mm;height:90mm;object-fit:cover;border-radius:5mm;border:1.2mm solid #FFC72C" src="{ROOT_REL}/tai-nguyen/trang/the_gioi_canopy.webp">'
            f'<div style="font:700 20pt Baloo 2;background:#FFC72C;border-radius:4mm;padding:2mm 8mm">Unit 1 · Time &amp; Date 1</div>'
            f'<div style="font:500 16pt \'Noto Sans CJK SC\'">时间和日期（一）</div>'
            f'<div style="margin-top:4mm;font:400 13pt Andika;display:flex;flex-direction:column;gap:4mm;width:130mm">'
            f'<div style="display:flex;gap:3mm;align-items:flex-end">My name: <i style="flex:1;border-bottom:.4mm solid #666;height:7mm"></i></div>'
            f'<div style="display:flex;gap:3mm;align-items:flex-end">My class: <i style="flex:1;border-bottom:.4mm solid #666;height:7mm"></i></div></div>'
            f'<div style="position:absolute;left:0;right:0;bottom:16mm;display:flex;justify-content:center;align-items:flex-end;gap:6mm">'
            + ''.join(f'<img class="stk" src="{ROOT_REL}/{KIDS[k]}" style="height:{h}mm;width:auto;filter:drop-shadow(0 .5mm .8mm rgba(0,0,0,.2))">'
                      for k, h in [('thay', 56), ('leo', 50), ('xiaomei', 48), ('anna', 48), ('bong', 50)]) + '</div>'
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
    r += row(8, '', '<div class="item"><div style="flex:1"><div class="sent"><b>Read aloud. <span class="zhx">读一读。</span></b></div><div class="zhx" style="font:500 13pt Noto Sans CJK SC">现在是十月。</div><div class="py">Xiànzài shì shíyuè.</div></div></div>')
    tot = ('<div class="ex" style="display:flex;align-items:center;gap:4mm"><div class="sent"><b>Total</b></div>'
           '<i style="width:24mm;border-bottom:.4mm solid #444;height:8mm;display:block"></i><div class="sent">/ 16</div>'
           '<div style="margin-left:auto;display:flex;gap:1.5mm">' + ''.join(f'<svg class="star" viewBox="0 0 24 24"><path d="M12 2l3 7 7.5.6-5.7 4.9 1.8 7.4L12 17.9 5.4 21.9l1.8-7.4L1.5 9.6 9 9z" fill="#fff" stroke="#c9a227" stroke-width="1.2"/></svg>' for _ in range(3)) +
           '</div></div>')
    hint = ('<div class="sent" style="font-size:8.5pt;color:#7A6A58">Swap books with your partner. Your partner marks each answer: '
            '2 = all correct · 1 = nearly · 0 = not yet.</div>')
    body = hint + r + tot
    return page(body, 'Check-up 1 · Unit 1', 'Time & Date 1 · 时间和日期（一）', '✓', qr_html=qr('u1-check', 'Listen', '听一听', 'Check-up'), foot='Check-up')

def check_key():
    def stp(c):
        return f'<div style="display:flex;gap:.7mm;margin-top:1.2mm;align-items:center">{tzg_steps(c, 8)}<span style="font:600 7pt Andika;color:#8a7a66;margin-left:2mm">check the strokes: the red stroke is the new one</span></div>'
    body = ('<div class="vi"><h2>Partner key · Check-up 1 · Unit 1</h2>'
            '<table><tr><th>#</th><th>Answer</th></tr>'
            '<tr><td>1</td><td class="key">Saturday</td></tr><tr><td>2</td><td class="key">October</td></tr>'
            '<tr><td>3</td><td class="key">two (It\'s two o\'clock.)</td></tr><tr><td>4</td><td class="key">Friday</td></tr>'
            f'<tr><td>5</td><td class="key">三 (今天星期三。){stp("三")}</td></tr><tr><td>6</td><td class="key">七 (现在七点。){stp("七")}</td></tr>'
            f'<tr><td>7</td><td class="key">六 (现在是六月。){stp("六")}</td></tr><tr><td>8</td><td class="key">现在是十月。 Xiànzài shì shíyuè.</td></tr></table>'
            '<h3>Score each answer</h3><table><tr><td><b>2</b></td><td>All correct (spelling too)</td></tr>'
            '<tr><td><b>1</b></td><td>Nearly correct – one small mistake</td></tr><tr><td><b>0</b></td><td>Not yet – try again next time</td></tr></table>'
            '<h3>Stars</h3><table><tr><td>14–16</td><td>★★★</td></tr><tr><td>10–13</td><td>★★</td></tr><tr><td>0–9</td><td>★ (practise and try again)</td></tr></table></div>')
    return page(body, 'Partner key', 'Check-up 1 · Unit 1', '✓', foot='Cut or fold – for your partner only')


def pages_con():
    """24 trang: bìa, mở unit, mỗi buổi 5 trang (Anh 1, Anh 2, Bridge 英中桥, Trung 听说, Trung 读写), Check-up và đáp án đôi bạn. Truyện nằm ở reader A5 riêng (wb_reader.py)."""
    import wb_en, wb_zh_pages, wb_br_pages
    pages = [cover(), opener()]
    for sess in (3, 4, 5, 6): pages += wb_en.en_pages(sess) + wb_br_pages.br_pages(sess) + wb_zh_pages.zh_pages(sess)
    return pages + [check_up(), check_key()]

if __name__ == '__main__':
    open(os.path.join(OUT, 'wb_u1_con.html'), 'w', encoding='utf-8').write(doc(''.join(pages_con()), 'Canopy Workbook Unit 1 (sample)'))
    print('đã ghi out/wb_u1_con.html')
