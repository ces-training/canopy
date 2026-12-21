# -*- coding: utf-8 -*-
"""Dựng trang BRIDGE (英中桥) mỗi buổi 3–6 từ dữ liệu wb_br.py. Không gọi mạng.
Mọi chữ Trung dành cho con đều kèm pinyin; trang của con không có tiếng Việt."""
import os
from wb_lib import *
import wb_zh, wb_br
from wb_br import EX, LV, LET, bank_of, is_zh

ZF = "Noto Sans CJK SC"
EXM = '<span class="exm">example</span>'

def py(zh):
    if zh not in wb_zh.PY: raise SystemExit('Thiếu pinyin cho: ' + zh)
    return wb_zh.PY[zh]

def N(k): return f'<b class="nn">{k}</b>'

def txt(s, size=10.5, zsize=10.5):
    """chữ hiển thị của một thẻ hoặc một câu: tiếng Trung kèm pinyin bên dưới, tiếng Anh một dòng"""
    if is_zh(s):
        return f'<div class="bt"><span class="zhx" style="font:500 {zsize}pt {ZF}">{s}</span><div class="py">{py(s)}</div></div>'
    return f'<div class="bt"><span class="en" style="font:400 {size}pt Andika">{E(s)}</span></div>'

def card(letter, s, exa=False, w=False):
    return f'<div class="bc{" exa" if exa else ""}{" w" if w else ""}"><b>{letter}</b>{txt(s, 9.8)}</div>'

def bank_html(sess, i):
    e = EX[sess][i]; b = bank_of(sess, i)
    cols = e.get('cols', 7 if e['lv'] == 'w' else 4)
    cards = ''.join(card(LET[j], t, exa=(t == e['ex'][1]), w=(e['lv'] == 'w')) for j, t in enumerate(b))
    return f'<div class="bk" style="grid-template-columns:repeat({cols},minmax(0,1fr))">{cards}</div>'

def ans_row(sess, i):
    e = EX[sess][i]; b = bank_of(sess, i)
    ex_letter = LET[b.index(e['ex'][1])]
    cells = f'<span class="ar">{EXM}<span class="ab ex">{ex_letter}</span></span>'
    cells += ''.join(f'<span class="ar">{N(k)}<span class="ab"></span></span>' for k in range(1, len(e['items']) + 1))
    return f'<div class="arow">{cells}</div>'

def b_lis(sess, i):
    return bank_html(sess, i) + ans_row(sess, i)

def b_rd(sess, i):
    e = EX[sess][i]; b = bank_of(sess, i)
    cols = 3
    g = e['lv'] == 'g'; zs = 9.4 if g else 10.2; zz = 9.4 if g else 10.5
    ex_letter = LET[b.index(e['ex'][1])]
    cells = f'<div class="rc">{EXM}{txt(e["ex"][0], zs, zz)}<span class="ab ex">{ex_letter}</span></div>'
    for k, (s, a) in enumerate(e['items'], 1):
        cells += f'<div class="rc">{N(k)}{txt(s, zs, zz)}<span class="ab"></span></div>'
    return bank_html(sess, i) + f'<div class="rg{" g" if g else ""}" style="grid-template-columns:repeat({cols},minmax(0,1fr))">{cells}</div>'

def b_same(sess, i):
    e = EX[sess][i]
    def cell(lab, en, zh, box):
        return (f'<div class="sm">{lab}<div class="st"><div class="se"><i>EN</i>{E(en)}</div>'
                f'<div class="sz"><i>中</i><div><span class="zhx" style="font:500 10.5pt {ZF}">{zh}</span><div class="py">{py(zh)}</div></div></div></div>{box}</div>')
    en, zh, ok = e['ex']
    cells = cell(EXM, en, zh, tickbox('y' if ok else 'n'))
    for k, (en, zh, ok) in enumerate(e['items'], 1): cells += cell(N(k), en, zh, tickbox(None))
    return f'<div class="smg">{cells}</div>'

HEAD = {'lis': ('听一听，选一选。', 'Tīng yi tīng, xuǎn yi xuǎn.'), 'rd': ('读一读，选一选。', 'Dú yi dú, xuǎn yi xuǎn.'), 'same': ('意思一样吗？', 'Yìsi yíyàng ma?')}
LVCLS = {'w': 'w', 'p': 'p', 's': 's', 'g': 'g'}

SKILL = {'lis': 'Listen', 'rd': 'Read', 'same': 'Read'}

def build_ex(sess, i, last=False):
    e = EX[sess][i]; k = e['k']; n = i + 1
    t, p = HEAD[k]
    if e.get('lv') == 'g': t, p = '读一读，选标题。', 'Dú yi dú, xuǎn biāotí.'
    name, zhn, pyn = LV[e['lv']]
    lvl = f'<span class="lvl {LVCLS[e["lv"]]}">{name} <i>{zhn} {pyn}</i></span>'
    dr = {'ez': 'EN <i>→</i> 中', 'ze': '中 <i>→</i> EN'}[e['dir']] if k != 'same' else 'EN <i>=</i> 中 ?'
    title = f'{lvl}{t}<small>{p}</small><span class="dir">{SKILL[k]} · {dr}</span>'
    qh = qr(e['code'], 'Listen', '听一听', f'Bridge · {name}') if k == 'lis' else ''
    body = {'lis': b_lis, 'rd': b_rd, 'same': b_same}[k](sess, i)
    return ex(n, title, body, sub='', qr_html=qh)

def br_page(sess):
    th = wb_br.THEME[sess]
    body = ''.join(build_ex(sess, i) for i in range(len(EX[sess])))
    gx = wb_br.GIST.get(sess)
    if gx: body += gx(sess)
    h = page(body, '英中桥 · Bridge', 'yīng-zhōng qiáo · Same meaning, two languages. Write the letter.', sess, zh=True, qr_html='', foot=f'Session {sess} · Bridge 桥 · {th[0]} {th[2]}')
    return h.replace('class="page zh"', 'class="page zh br"', 1)

def br_pages(sess): return [br_page(sess)]

if __name__ == '__main__':
    out = os.path.join(HERE, 'out'); os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'wb_br_test.html'), 'w', encoding='utf-8').write(doc(''.join(br_page(s) for s in (3, 4, 5, 6)), 'Bridge test'))
    print('đã ghi out/wb_br_test.html')
