# -*- coding: utf-8 -*-
"""Dựng 2 trang tiếng Trung mỗi buổi (A = 听说 nghe–nói, B = 读写 đọc–viết) từ dữ liệu wb_zh.py.
Không gọi mạng. Mọi chữ Trung dành cho con đều kèm pinyin; trang của con không có tiếng Việt."""
import os
from wb_lib import *
import wb_zh
from wb_zh import EX, PY, LET, TU, TG, SUN, DAYPIC

ZF = "Noto Sans CJK SC"

def py(zh):
    if zh not in PY: raise SystemExit('Thiếu pinyin cho: ' + zh)
    return PY[zh]

def N(k): return f'<b class="nn">{k}</b>'
EXM = '<span class="exm">example</span>'

def blank_zh(zh, letter=None):
    """ô trống {} thành ô vuông trong câu; câu mẫu có sẵn chữ cái"""
    if letter:
        return zh.replace('{}', f'<span class="bx ex">{letter}</span>')
    return zh.replace('{}', '<span class="bx"></span>')

def zt(zh, size=11.5, align='', letter=None):
    """chữ Trung + dòng pinyin (ô trống {} thành ô vuông trong chữ và gạch ngắn trong pinyin)"""
    p = py(zh).replace('{}', '＿')
    st = 'line-height:1.2;' + (f'text-align:{align};' if align else '')
    return f'<div style="{st}"><span class="zhx" style="font:500 {size}pt {ZF}">{blank_zh(zh, letter)}</span><div class="py">{p}</div></div>'

def xb(top, small=''):
    return f'<span class="xb">{top}<small>{small}</small></span>'

def sz(p, sq, st=None):
    """chọn cỡ: tranh vuông rộng sq mm; tranh dải ngày (đã cắt băng) rộng hơn nên dùng cỡ st"""
    st = st or sq
    base = os.path.basename(p).split('.')[0]
    return img(p, st if ('/cp/tu/' in p and base in STRIPS) else sq)

# ---------------------------------------------------------------- bài nghe
def b_l_tick(e):
    allit = [('ex', e['ex'][0], e['ex'][2])] + [('i', p, ok) for p, _, ok in e['items']]
    cells = ''; k = 0
    for kind, pic, ok in allit:
        if kind == 'ex': lab = EXM; box = tickbox('y' if ok else 'n')
        else: k += 1; lab = N(k); box = tickbox(None)
        cells += f'<div class="item" style="gap:1.8mm">{lab}{sz(pic, 15, 19)}{box}</div>'
    return f'<div class="g3">{cells}</div>'

def has_strip(pics):
    return any(('/cp/tu/' in p and os.path.basename(p).split('.')[0] in STRIPS) for p in pics)

def pic6(pics, sq, st=None, row=False):
    cells = ''.join(f'<div class="p">{sz(p, sq, st)}<b>{LET[i]}</b></div>' for i, p in enumerate(pics))
    return f'<div class="pk{" row6" if row else ""}">{cells}</div>'

def ans_list(ex_idx, n, grid=False):
    rows = f'<div class="r">{EXM}<span class="ab ex">{LET[ex_idx]}</span></div>'
    rows += ''.join(f'<div class="r">{N(k)}<span class="ab"></span></div>' for k in range(1, n + 1))
    return f'<div class="alist{" g" if grid else ""}">{rows}</div>'

def b_l_pic6(e):
    if has_strip(e['pics']):
        return f'<div style="display:flex;gap:8mm;align-items:center">{pic6(e["pics"], 17, 19)}{ans_list(e["ex"][1], len(e["items"]), grid=True)}</div>'
    return f'<div style="display:flex;flex-direction:column;gap:2.4mm">{pic6(e["pics"], 22, row=True)}{ans_list(e["ex"][1], len(e["items"]))}</div>'

def b_l_pic3(e):
    allit = [('ex', e['ex'][1], e['ex'][2])] + [('i', p, i) for _, p, i in e['items']]
    cells = ''; k = 0
    for kind, pics, idx in allit:
        if kind == 'ex': lab = EXM
        else: k += 1; lab = N(k)
        ps = ''.join(f'<div class="p{" exa" if kind == "ex" and i == idx else ""}">{sz(p, e.get("w", 15), 14)}<b>{LET[i]}</b></div>' for i, p in enumerate(pics))
        ps = f'<div class="ps">{ps}</div>'
        cells += f'<div class="c3"><div class="lb">{lab}</div>{ps}</div>'
    return f'<div class="g2c3">{cells}</div>'

def opt3(opts, idx=None, ex=False):
    o = ''
    for i, z in enumerate(opts):
        cls = ' exa' if ex and i == idx else ''
        o += f'<div class="opt{cls}"><b>{LET[i]}</b>{zt(z, 10)}</div>'
    return f'<div class="opt3">{o}</div>'

def b_l_txt3(e):
    rows = f'<div class="r3">{EXM}{opt3(e["ex"][1], e["ex"][2], True)}</div>'
    for k, (q, opts, idx) in enumerate(e['items'], 1):
        rows += f'<div class="r3">{N(k)}{opt3(opts)}</div>'
    return f'<div class="rows3">{rows}</div>'

# ---------------------------------------------------------------- bài đọc
def b_r_tick(e):
    allit = [('ex', e['ex'][0], e['ex'][1], e['ex'][2])] + [('i', p, z, ok) for p, z, ok in e['items']]
    cells = ''; k = 0
    for kind, pic, z, ok in allit:
        if kind == 'ex': lab = EXM; box = tickbox('y' if ok else 'n')
        else: k += 1; lab = N(k); box = tickbox(None)
        cells += (f'<div class="item" style="gap:1.8mm">{lab}{sz(pic, 14, 16)}<div style="flex:1"><span class="zhx" style="font:500 11.5pt {ZF}">{z}</span>'
                  f'<div class="py">{py(z)}</div></div>{box}</div>')
    return f'<div class="g3">{cells}</div>'

def b_r_pic6(e):
    rows = ''
    (q, a), xi = e['ex']
    rows += f'<div class="dl">{EXM}<div class="dt">{dlg(q, a)}</div><span class="ab ex">{LET[xi]}</span></div>'
    for k, ((q, a), i) in enumerate(e['items'], 1):
        rows += f'<div class="dl">{N(k)}<div class="dt">{dlg(q, a)}</div><span class="ab"></span></div>'
    return f'<div style="display:flex;gap:6mm;align-items:center"><div style="flex:1;display:flex;flex-direction:column;gap:1.2mm">{rows}</div>{pic6(e["pics"], 19)}</div>'

def dlg(q, a):
    """hội thoại hai câu trên một dòng, pinyin bên dưới"""
    return (f'<div style="line-height:1.2"><span class="zhx" style="font:500 11pt {ZF}">{q}<span style="display:inline-block;width:3mm"></span>{a}</span>'
            f'<div class="py">{py(q)} {py(a)}</div></div>')

def b_r_match(e):
    rows = f'<div class="mq">{EXM}<div style="flex:1">{zt(e["ex"][0], 11)}</div><span class="ab ex">{LET[e["ex"][1]]}</span></div>'
    for k, (q, i) in enumerate(e['items'], 1):
        rows += f'<div class="mq">{N(k)}<div style="flex:1">{zt(q, 11)}</div><span class="ab"></span></div>'
    ans = ''.join(f'<div class="ma"><b>{LET[i]}</b>{zt(a, 11)}</div>' for i, a in enumerate(e['answers']))
    return f'<div style="display:flex;gap:7mm"><div style="flex:1;display:flex;flex-direction:column;gap:1.3mm">{rows}</div><div style="flex:1;display:flex;flex-direction:column;gap:1.3mm">{ans}</div></div>'

def b_r_cloze(e):
    bank = ''.join(f'<span class="chip"><em>{LET[i]}</em><b>{w}</b><i>{py(w)}</i></span>' for i, w in enumerate(e['bank']))
    cells = ''
    s, xi = e['ex']
    cells += f'<div class="cz">{EXM}<div style="flex:1">{zt(s, 11, letter=LET[xi])}</div></div>'
    for k, (s, i) in enumerate(e['items'], 1):
        cells += f'<div class="cz">{N(k)}<div style="flex:1">{zt(s, 11)}</div></div>'
    return f'<div class="bank2">{bank}</div><div class="g2" style="gap:2mm 6mm">{cells}</div>'

# ---------------------------------------------------------------- bài nói (口试)
def b_rep(e):
    cells = ''
    for k, z in enumerate(e['items'], 1):
        cells += f'<div class="item" style="gap:2mm">{N(k)}<div style="flex:1">{zt(z, 11.5)}</div>{tickbox(None)}</div>'
    return f'<div class="g2" style="gap:1.8mm 6mm">{cells}</div>'

def b_ans(e):
    cells = ''
    for k, (pic, q, m) in enumerate(e['items'], 1):
        cells += (f'<div class="it-c" style="align-items:stretch;text-align:center;gap:1mm"><div style="display:flex;justify-content:center;align-items:center;position:relative;min-height:17mm">{sz(pic, 17, 15)}'
                  f'<span class="dn">{k}</span><span class="tkc">{tickbox(None)}</span></div>'
                  f'<div>{zt(q, 10, "center")}</div></div>')
    return f'<div class="g4">{cells}</div>'

def b_desc(e):
    cells = ''
    for k, (pic, cue, model) in enumerate(e['items'], 1):
        tag = ''
        if model:
            body = (f'<div><span class="zhx" style="font:500 10pt {ZF}">{"".join(model)}</span>'
                    f'<div class="py">{" ".join(py(m) for m in model)}</div></div>')
            tag = EXM.replace('class="exm"', 'class="exm" style="position:absolute;left:1mm;bottom:1mm;margin:0"')
        else:
            body = ''.join(f'<span class="chip"><b>{c}</b><i>{py(c)}</i></span>' for c in cue)
        cells += (f'<div class="it-c" style="align-items:stretch;gap:1mm"><div style="display:flex;justify-content:center;position:relative">{img(pic, 21)}'
                  f'<span class="dn">{k}</span><span class="tkc">{tickbox(None)}</span>{tag}</div><div style="text-align:center;min-height:9mm">{body}</div></div>')
    return f'<div class="g4">{cells}</div>'

def b_partner(e):
    b = ''.join(f'<div style="flex:1"><div class="bubble">{z}<div class=py>{p}</div></div></div>' for z, p in e['pairs'])
    out = f'<div style="display:flex;gap:3mm">{b}</div>'
    sv = e.get('survey')
    if sv:
        cols = ''
        for k in range(1, sv['n'] + 1):
            cols += (f'<div class="svc"><div class="nm2">{N(k)}My friend:<i></i></div>'
                     f'<div><span class="zhx" style="font:500 12pt {ZF};white-space:nowrap">{sv["pre"]}<span style="display:inline-block;width:8.4mm;height:8.4mm;border:.35mm solid #c0392b;vertical-align:middle;margin:0 .6mm;background:#fff"></span>{sv["post"]}</span>'
                     f'<div class="py">{sv["py"]}</div></div></div>')
        out += (f'<div class="svh"><span class="zhx" style="font:700 10.5pt {ZF}">问一问，写一写。</span>'
                f'<span class="py" style="margin-left:2mm">Wèn yi wèn, xiě yi xiě. · Ask 3 friends: </span>'
                f'<span class="zhx" style="font:500 10.5pt {ZF}">{sv["q"]}</span><span class="py" style="margin-left:1.5mm">{py(sv["q"])}</span></div>'
                f'<div style="display:grid;grid-template-columns:repeat({sv["n"]},1fr);gap:4mm;margin-top:1.4mm">{cols}</div>')
    return out

# ---------------------------------------------------------------- bài viết
def b_trace(e):
    rows = ''
    for ch, p in e['chars']:
        rows += (f'<div class="tz"><div class="cl"><div class="big">{ch}</div><div class="py">{p}</div></div>'
                 f'<div class="tzc"><div class="steps">{tzg_steps(ch, 7.0)}</div>'
                 f'<div style="display:flex;gap:1.3mm">{tzg_row(ch, 2, 3, 11.6)}</div></div></div>')
    return rows

def b_write(e):
    items = e['items']; picw = e.get('picw', 9)
    cells = ''
    for i, (pic, pre, post, p, _) in enumerate(items, 1):
        cells += (f'<div class="it-c" style="align-items:flex-start"><div style="display:flex;gap:2mm;align-items:center">'
                  f'<b style="font:800 10pt Baloo 2;color:#B8141C">{i}</b>{img(pic, picw)}</div>'
                  f'<div class="zhx" style="font:500 12pt {ZF};white-space:nowrap">{pre}<span style="display:inline-block;width:9mm;height:9mm;border:.35mm solid #c0392b;vertical-align:middle;margin:0 .6mm;background:#fff"></span>{post}</div>'
                  f'<div class="py">{p}</div></div>')
    return stroke_guide(e['guide']) + f'<div style="display:grid;grid-template-columns:repeat({len(items)},1fr);gap:3mm">{cells}</div>'

def b_order(e):
    rows = ''
    for k, (cards, ans) in enumerate(e['items'], 1):
        chips = ''.join(f'<span class="chip"><b>{c}</b><i>{py(c)}</i></span>' for c in cards)
        nch = len([c for c in ans if '\u4e00' <= c <= '\u9fff'])
        boxes = ''.join(tzg('', 'blank', 7.6) for _ in range(nch)) + f'<span class="pu">{ans[-1]}</span>'
        rows += f'<div class="ord">{N(k)}<div class="chips">{chips}</div><div class="bxs">{boxes}</div></div>'
    return rows

# ---------------------------------------------------------------- khung tiêu đề từng dạng
HEAD = {
    'l_tick': ('听一听，对的画 ✓，错的画 ✗。', 'Tīng yi tīng, duì de huà ✓, cuò de huà ✗. · Listen. Tick ✓ or cross ✗.'),
    'l_pic6': ('听一听，选一选。', 'Tīng yi tīng, xuǎn yi xuǎn. · Listen. Write the letter A–F in the box.'),
    'l_pic3': ('听对话，选图片。', 'Tīng duìhuà, xuǎn túpiàn. · Listen to the talk. Circle A, B or C.'),
    'l_txt3': ('听问题，选答案。', "Tīng wèntí, xuǎn dá'àn. · Listen to the question. Circle A, B or C."),
    'r_tick': ('看图，对的画 ✓，错的画 ✗。', 'Kàn tú, duì de huà ✓, cuò de huà ✗. · Look and read. Tick ✓ or cross ✗.'),
    'r_pic6': ('读对话，选图片。', 'Dú duìhuà, xuǎn túpiàn. · Read the talk. Write the letter A–F in the box.'),
    'r_match': ('连一连：问题和答案。', 'Lián yi lián. · Match each question to its answer. Write the letter A–F.'),
    'r_cloze': ('选词填空。', 'Xuǎn cí tiánkòng. · Choose a word. Write the letter A–F in the box.'),
    'rep': ('听一听，说一说。', 'Tīng yi tīng, shuō yi shuō. · Listen and say it after the voice. Tick ✓ when you have said it.'),
    'ans': ('听问题，回答。', 'Tīng wèntí, huídá. · Listen to the question. Answer it aloud. Tick ✓ when you have answered.'),
    'desc': ('看图，说一说。', 'Kàn tú, shuō yi shuō. · Look at the picture. Say two sentences. Tick ✓ when you have said them.'),
    'partner': ('说一说。', 'Shuō yi shuō. · Ask and answer with your partner.'),
    'trace': ('描一描，写一写。', 'Miáo yi miáo, xiě yi xiě. · Trace and write. The red stroke is the new stroke.'),
    'write': ('写一写。', None),
    'order': ('排一排，写一写。', 'Pái yi pái, xiě yi xiě. · Put the words in order. Write the sentence.'),
}
BADGE = {'l_tick': 'L1', 'l_pic6': 'L2', 'l_pic3': 'L3', 'l_txt3': 'L4', 'r_tick': 'R1', 'r_pic6': 'R2', 'r_match': 'R3', 'r_cloze': 'R4'}
KORAL = {'rep': '口试 1', 'ans': '口试 2', 'desc': '口试 3'}
BUILD = {'l_tick': b_l_tick, 'l_pic6': b_l_pic6, 'l_pic3': b_l_pic3, 'l_txt3': b_l_txt3, 'r_tick': b_r_tick, 'r_pic6': b_r_pic6, 'r_match': b_r_match,
         'r_cloze': b_r_cloze, 'rep': b_rep, 'ans': b_ans, 'desc': b_desc, 'partner': b_partner, 'trace': b_trace, 'write': b_write, 'order': b_order}
FLEX = {'partner', 'order', 'desc'}

def build_ex(n, e, last=False):
    k = e['k']; title, sub = HEAD[k]
    if k == 'write': sub = e['sub']
    if k == 'partner' and e.get('survey'): title, sub = '说一说，问一问。', 'Shuō yi shuō, wèn yi wèn. · Ask and answer with your partner. Then ask 3 friends and write their answers.'
    qh = ''
    if e.get('code'):
        small = f'YCT 2 · {BADGE[k]}' if k in BADGE else KORAL[k]
        qh = qr(e['code'], 'Listen', '听一听', small)
    elif k in BADGE:
        qh = xb('YCT 2', {'r_tick': 'Reading 1', 'r_pic6': 'Reading 2', 'r_match': 'Reading 3', 'r_cloze': 'Reading 4'}[k])
    elif k == 'desc':
        qh = xb('口试', '3 · 看图说话')
    deco = sticker(e['who'], 40 if len(e.get('chars', [])) >= 3 else 34) if k == 'trace' and e.get('who') else ''
    return ex(n, title, BUILD[k](e), sub=sub, qr_html=qh, flex=(last and k in FLEX), deco=deco)

def zh_page(sess, part):
    S = EX[sess]; th = S['theme']
    n0 = 0 if part == 'A' else len(S['A'])
    lst = S[part]
    body = ''.join(build_ex(n0 + i + 1, e, last=(i == len(lst) - 1)) for i, e in enumerate(lst))
    if part == 'A': title, sub = '听说 · Listen & Speak', f'tīngshuō · {th[0]} · {th[2]}'
    else: title, sub = '读写 · Read & Write', f'dúxiě · {th[0]} · {th[2]}'
    return page(body, title, sub, sess, zh=True, qr_html='', foot=f'Session {sess} · 中文 {1 if part == "A" else 2}/2')

def zh_pages(sess):
    return [zh_page(sess, 'A'), zh_page(sess, 'B')]
