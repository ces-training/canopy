"""Thư viện dựng trang workbook Canopy: hàng viết 4 dòng, ô 田字格, QR, thẻ tick, nối, v.v.
Không dùng khoá, không gọi mạng. Tranh và giọng lấy từ kho canopy (tai-nguyen/…)."""
import json, os, random, html, re
import segno

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
ROOT_REL = '../../..'          # từ cong-cu/workbook/out/ về gốc kho
NGHE_URL = 'https://ces-training.github.io/canopy/nghe/?t='
E = html.escape

def pic_path(p):
    if not os.path.exists(os.path.join(REPO, p)):
        raise SystemExit('Thiếu tranh: ' + p)
    return p

STRIPS = {'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'week'}
def img(p, w=28, h=None, cls=''):
    h = h or w
    pic_path(p)
    base = os.path.basename(p).split('.')[0]
    if '/cp/tu/' in p and base in STRIPS:
        # tranh dải tuần: cắt lấy băng giữa (ô sao) cho to, rõ
        cw = round(w * 1.55, 1); iw = cw / 0.90; ch = round(iw * 0.31, 1)
        return (f'<span class="strip" style="display:block;flex:none;width:{cw}mm;height:{ch}mm;overflow:hidden;border-radius:1.6mm;background:#FFF6E4;position:relative">'
                f'<img src="{ROOT_REL}/{p}" style="position:absolute;width:{iw:.1f}mm;height:{iw:.1f}mm;left:{-0.05*iw:.1f}mm;top:{-0.335*iw:.1f}mm"></span>')
    return f'<img class="pic {cls}" style="width:{w}mm;height:{h}mm" src="{ROOT_REL}/{p}">'

# ---------- hàng viết 4 dòng (tiếng Anh) ----------
def wrow(text='', mode='blank', w=92, h=11.2, size=7.2, cls=''):
    top, mid, base, bot = 0.9, 4.5, 8.1, 10.5
    s = [f'<svg class="row {cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">']
    s.append(f'<line x1="0" x2="{w}" y1="{top}" y2="{top}" stroke="#bcd3ea" stroke-width=".25"/>')
    s.append(f'<line x1="0" x2="{w}" y1="{mid}" y2="{mid}" stroke="#e7a3a8" stroke-width=".25" stroke-dasharray="1.2 1"/>')
    s.append(f'<line x1="0" x2="{w}" y1="{base}" y2="{base}" stroke="#7fa6cf" stroke-width=".35"/>')
    s.append(f'<line x1="0" x2="{w}" y1="{bot}" y2="{bot}" stroke="#bcd3ea" stroke-width=".25"/>')
    if text and mode == 'trace':
        s.append(f'<text x="1.2" y="{base}" font-family="Andika" font-size="{size}" fill="#cfcfcf">{E(text)}</text>')
    elif text and mode == 'model':
        s.append(f'<text x="1.2" y="{base}" font-family="Andika" font-size="{size}" fill="#333">{E(text)}</text>')
    s.append('</svg>')
    return ''.join(s)

def boxes(n):
    return '<div class="boxes">' + '<b></b>' * n + '</div>'

def scramble(word, seed):
    letters = list(word.replace(' ', '').replace("'", ''))
    r = random.Random(seed)
    for _ in range(50):
        r.shuffle(letters)
        if ''.join(letters) != word.replace(' ', '').replace("'", ''):
            break
    return letters

def scr_boxes(word, seed):
    return '<div class="scr">' + ''.join(f'<b>{E(c)}</b>' for c in scramble(word, seed)) + '</div>'

def filled_boxes(word):
    return '<div class="boxes">' + ''.join(f'<b style="display:flex;align-items:center;justify-content:center;font:700 11pt Andika;color:#0b6e6a">{E(c)}</b>' for c in word) + '</div>'

TICK = ('<svg viewBox="0 0 24 24" class="tkb"><rect x="1" y="1" width="22" height="22" rx="4" fill="#fff" stroke="#8a7a66" stroke-width="1.2"/>'
        '<path d="M6 12.5l4 4 8-9" fill="none" stroke="#2e9e62" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CROSS = ('<svg viewBox="0 0 24 24" class="tkb"><rect x="1" y="1" width="22" height="22" rx="4" fill="#fff" stroke="#8a7a66" stroke-width="1.2"/>'
         '<path d="M7 7l10 10M17 7L7 17" fill="none" stroke="#d63a3a" stroke-width="2.8" stroke-linecap="round"/></svg>')
EMPTY = ('<svg viewBox="0 0 24 24" class="tkb"><rect x="1" y="1" width="22" height="22" rx="4" fill="#fff" stroke="#8a7a66" stroke-width="1.2"/></svg>')

def tickbox(state=None):
    return '<div class="tk">' + {'y': TICK, 'n': CROSS, None: EMPTY}[state] + '</div>'

# ---------- ô 田字格 ----------
HANZI = {}
def hz(ch):
    if ch not in HANZI:
        HANZI[ch] = json.load(open(os.path.join(HERE, 'hanzi', ch + '.json'), encoding='utf-8'))
    return HANZI[ch]

STEP_OLD = '#2b2b2b'   # các nét đã viết
STEP_NEW = '#d6262e'   # nét mới (highlight)

def n_strokes(ch):
    return len(hz(ch)['strokes'])

def tzg(ch, mode='blank', size=17, k=None):
    """mode: model (cả chữ, nét đen), step (k nét đầu: nét thứ k tô đỏ, các nét trước đen),
    trace (xám nhạt để tô), blank (ô trống)"""
    g = [f'<svg viewBox="0 0 100 100" style="width:{size}mm;height:{size}mm;flex:none" xmlns="http://www.w3.org/2000/svg">',
         '<rect x=".6" y=".6" width="98.8" height="98.8" fill="#fff" stroke="#c0392b" stroke-width="1.1"/>',
         '<line x1="50" y1="1" x2="50" y2="99" stroke="#e9a0a0" stroke-width=".7" stroke-dasharray="3 2.4"/>',
         '<line x1="1" y1="50" x2="99" y2="50" stroke="#e9a0a0" stroke-width=".7" stroke-dasharray="3 2.4"/>',
         '<line x1="1" y1="1" x2="99" y2="99" stroke="#f1c4c4" stroke-width=".5" stroke-dasharray="2 2.6"/>',
         '<line x1="99" y1="1" x2="1" y2="99" stroke="#f1c4c4" stroke-width=".5" stroke-dasharray="2 2.6"/>']
    if mode in ('model', 'trace', 'step') and ch:
        d = hz(ch)
        if mode == 'step':
            paths = ''.join(f'<path d="{p}" fill="{STEP_NEW if i == k - 1 else STEP_OLD}"/>' for i, p in enumerate(d['strokes'][:k]))
            fill = STEP_OLD
        else:
            paths = ''.join(f'<path d="{p}"/>' for p in d['strokes'])
            fill = '#222' if mode == 'model' else '#d2d2d2'
        g.append(f'<g transform="translate(5.5 5.5) scale(0.0879)"><g transform="scale(1,-1) translate(0,-900)" fill="{fill}">{paths}</g></g>')
    g.append('</svg>')
    return ''.join(g)

def tzg_steps(ch, size=9.5):
    """Một dòng hiện từng nét của chữ: ô k có k nét đầu, nét thứ k tô đỏ."""
    return ''.join(tzg(ch, 'step', size, k) for k in range(1, n_strokes(ch) + 1))

def stroke_guide(chars, size=7.2):
    """Dải hướng dẫn nét cho các chữ cần viết: mỗi chữ một nhóm ô, ô thứ k có k nét đầu (nét mới đỏ)."""
    grp = ''.join(f'<div class="sg">{tzg_steps(c, size)}</div>' for c in chars)
    return f'<div class="sguide"><span>How to write</span>{grp}</div>'

def tzg_row(ch, n_trace=2, n_blank=3, size=17):
    return tzg(ch, 'model', size) + ''.join(tzg(ch, 'trace', size) for _ in range(n_trace)) + ''.join(tzg(ch, 'blank', size) for _ in range(n_blank))

# ---------- QR ----------
QR_PY = {'听一听': 'tīng yi tīng', '听所有的故事': 'tīng suǒyǒu de gùshi'}
def qr(code, label_top='Listen', label_zh='听一听', small=None):
    url = NGHE_URL + code
    q = segno.make(url, error='m', micro=False)
    svg = q.svg_inline(scale=1, border=1, dark='#222222', light='#ffffff', omitsize=True)
    return (f'<div class="qr">{svg}<span>{E(label_top)}<small>{E(label_zh)}{(" " + E(QR_PY[label_zh])) if label_zh in QR_PY else ""}{" · " + E(small) if small else ""}</small></span></div>')

def qr_url(code):
    return NGHE_URL + code

# ---------- khung trang ----------
KIDS = {'leo': 'tai-nguyen/nhan-vat/kids_leo_a.webp', 'xiaomei': 'tai-nguyen/nhan-vat/kids_xiaomei_a.webp',
        'anna': 'tai-nguyen/nhan-vat/kids_anna_a.webp', 'bong': 'tai-nguyen/nhan-vat/kids_bong_a.webp',
        'thay': 'tai-nguyen/cp/nhan-vat/thay_nam_a.webp'}
def sticker(who, h=40, right=6, bottom=1.5, flip=False):
    """Nhân vật có sẵn (nền trong suốt) đặt tuyệt đối trong khung bài, không đẩy bố cục."""
    p = pic_path(KIDS[who])
    fl = 'transform:scaleX(-1);' if flip else ''
    return (f'<img class="stk" src="{ROOT_REL}/{p}" style="position:absolute;right:{right}mm;bottom:{bottom}mm;height:{h}mm;width:auto;{fl}'
            f'filter:drop-shadow(0 .5mm .7mm rgba(0,0,0,.18))">')

def narrow(html_, mm=128):
    return f'<div style="max-width:{mm}mm">{html_}</div>'

def ex(n, title, body, sub='', qr_html='', cls='', flex=False, deco=''):
    sub_h = f'<em>{sub}</em>' if sub else ''
    return (f'<section class="ex {cls}{" flex" if flex else ""}"><div class="eh"><span class="n">{n}</span>'
            f'<div class="t">{title}{sub_h}</div>{qr_html}</div>{body}{deco}</section>')

def page(body, title, sub, no, tag='Canopy · Unit 1', zh=False, qr_html='', foot='', cream=False, name=True):
    zc = ' zh' if zh else ''
    return (f'<div class="page{zc}{" cream" if cream else ""}"><div class="hd"><span class="tag">{E(tag)}</span>'
            f'<div class="ttl">{title}<small>{sub}</small></div>{qr_html}'
            f'{"<span class=\"nm\">Name<i></i></span>" if name else ""}<span class="no">{E(str(no))}</span></div>{body}'
            f'<div class="ft"><span>Canopy Workbook · Unit 1 · Time &amp; Date 1</span><span>{E(foot)}</span></div></div>')

def doc(pages_html, title='Canopy Workbook', css='../wb.css'):
    # "Baloo 2" có chữ số nên viết không ngoặc trong font:… là sai cú pháp, trình duyệt bỏ cả dòng; thêm nháy cho mọi chỗ còn thiếu
    pages_html = re.sub(r"(?<!['\"])Baloo 2(?!['\"])", "'Baloo 2'", pages_html)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{E(title)}</title>'
            f'<link rel="stylesheet" href="{css}"></head><body>{pages_html}</body></html>')
