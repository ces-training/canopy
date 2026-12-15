"""Dựng 40 thẻ tranh bằng chương trình (số thứ tự, thứ, tháng, giờ, buổi trong ngày, chữ cái). Không tốn tiền.
Ra: tranh_prog/<slug>.webp (600x600). Đọc bang_ghep_tranh.json['prog'].  python3 -I dung_the_chuong_trinh.py"""
import json, math, os, re, hashlib
from playwright.sync_api import sync_playwright
from PIL import Image
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
OUT = f'{K}/tranh_prog'; os.makedirs(OUT, exist_ok=True)
PROG = json.load(open(f'{K}/bang_ghep_tranh.json', encoding='utf8'))['prog']
BG, INK, BLUE, ORG, GRN, YEL, RED, PALE, SKY, GRY = '#FFF4E8', '#5B3A29', '#6BB6E8', '#F4A259', '#7BC47F', '#FFD35C', '#E86A5C', '#FFFFFF', '#CFE8F7', '#E7DCCF'
FONT = "font-family:'Poppins',sans-serif;font-weight:700"


def slug(s):
    s = re.sub(r"[^a-z0-9]+", '_', s.lower()).strip('_')
    return s or hashlib.md5(s.encode()).hexdigest()[:8]


def svg(body, bg=BG):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600"><rect width="600" height="600" fill="{bg}"/>{body}</svg>'


def rect(x, y, w, h, fill, r=14, sw=5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'


def text(x, y, s, size=60, fill=INK, anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}" style="{FONT}">{s}</text>'


def star(cx, cy, R, fill=YEL):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; r = R if i % 2 == 0 else R * .45
        pts.append(f'{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'


def person(cx, cy, fill, s=1.0):
    return (f'<circle cx="{cx}" cy="{cy - 34 * s}" r="{22 * s}" fill="{PALE}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{cx - 24 * s}" y="{cy - 8 * s}" width="{48 * s}" height="{62 * s}" rx="{20 * s}" fill="{fill}" stroke="{INK}" stroke-width="4"/>')


def queue(n, k):          # hàng n bạn, bạn thứ k (1-based) màu vàng có sao
    b = ''; gap = 70 if n <= 8 else 60; x0 = (600 - (n - 1) * gap) / 2
    for i in range(n):
        hi = (i == k - 1)
        b += person(x0 + i * gap, 330, YEL if hi else BLUE, 1.0 if n > 5 else 1.15)
    b += star(x0 + (k - 1) * gap, 190, 38)
    # mũi tên chỉ hướng đầu hàng
    b += f'<path d="M{x0 - 20} 460 H{x0 + (n - 1) * gap + 20}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    return svg(b)


def week_strip(hi_idx, extra=''):
    b = ''; names = 7; w = 74; x0 = (600 - names * w) / 2
    for i in range(names):
        col = ORG if i >= 5 else BLUE
        fill = YEL if i == hi_idx else PALE
        b += rect(x0 + i * w + 4, 250, w - 8, 150, fill, 12)
        b += f'<rect x="{x0 + i * w + 4}" y="250" width="{w - 8}" height="40" rx="12" fill="{col}" stroke="{INK}" stroke-width="5"/>'
        if i == hi_idx:
            b += star(x0 + i * w + w / 2, 345, 22, RED)
    return svg(b + extra)


def month_grid(hi):       # 12 tháng 4x3, tô tháng hi (1-12) hoặc hi=None: tất cả
    b = ''; cw, ch = 118, 96; x0, y0 = (600 - 4 * cw) / 2, 130
    for i in range(12):
        c, r = i % 4, i // 4
        on = hi is None or i + 1 == hi
        fill = YEL if on else PALE
        b += rect(x0 + c * cw + 6, y0 + r * (ch + 14), cw - 12, ch, fill, 12)
        b += f'<rect x="{x0 + c * cw + 6}" y="{y0 + r * (ch + 14)}" width="{cw - 12}" height="26" rx="10" fill="{RED if on else BLUE}" stroke="{INK}" stroke-width="4"/>'
    return svg(b)


def calendar_page(day_hi=None, rows=5, extra=''):
    b = rect(90, 90, 420, 430, PALE, 22) + f'<rect x="90" y="90" width="420" height="84" rx="22" fill="{RED}" stroke="{INK}" stroke-width="5"/>'
    b += f'<circle cx="170" cy="86" r="12" fill="{INK}"/><circle cx="430" cy="86" r="12" fill="{INK}"/>'
    cw, ch = 54, 58; x0, y0 = 108, 196; n = 0
    for r in range(rows):
        for c in range(7):
            n += 1
            hi = (n == day_hi)
            x, y = x0 + c * (cw + 4), y0 + r * (ch + 4)
            if n > 31: fill = GRY
            elif hi: fill = YEL
            else: fill = '#FFFFFF'
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="9" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
            if hi: b += star(x + cw / 2, y + ch / 2, 20, RED)
    return svg(b + extra)


def clock(h, m, numerals=True, wedge=None, extra=''):
    cx = cy = 300; R = 230; b = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{PALE}" stroke="{INK}" stroke-width="10"/>'
    if wedge:
        a0, a1 = -90, -90 + wedge * 6
        x1, y1 = cx + 190 * math.cos(math.radians(a0)), cy + 190 * math.sin(math.radians(a0))
        x2, y2 = cx + 190 * math.cos(math.radians(a1)), cy + 190 * math.sin(math.radians(a1))
        b += f'<path d="M{cx} {cy} L{x1:.1f} {y1:.1f} A190 190 0 {1 if wedge > 30 else 0} 1 {x2:.1f} {y2:.1f} Z" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'
    for i in range(60):
        a = math.radians(i * 6 - 90); l = 22 if i % 5 == 0 else 10; w = 6 if i % 5 == 0 else 3
        b += f'<line x1="{cx + (R - 12) * math.cos(a):.1f}" y1="{cy + (R - 12) * math.sin(a):.1f}" x2="{cx + (R - 12 - l) * math.cos(a):.1f}" y2="{cy + (R - 12 - l) * math.sin(a):.1f}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'
    if numerals:
        for n in range(1, 13):
            a = math.radians(n * 30 - 90)
            b += text(cx + 160 * math.cos(a), cy + 160 * math.sin(a) + 17, str(n), 46)
    ah = math.radians((h % 12) * 30 + m * .5 - 90); am = math.radians(m * 6 - 90)
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx + 105 * math.cos(ah):.1f}" y2="{cy + 105 * math.sin(ah):.1f}" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx + 160 * math.cos(am):.1f}" y2="{cy + 160 * math.sin(am):.1f}" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="14" fill="{INK}"/>'
    return svg(b + extra)


def sun(cx, cy, r=70):
    rays = ''.join(f'<line x1="{cx + (r + 14) * math.cos(a):.1f}" y1="{cy + (r + 14) * math.sin(a):.1f}" x2="{cx + (r + 44) * math.cos(a):.1f}" y2="{cy + (r + 44) * math.sin(a):.1f}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
                   for a in [i * math.pi / 6 for i in range(12)])
    return rays + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{YEL}" stroke="{INK}" stroke-width="6"/>'


def moon(cx, cy, r=80):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{YEL}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="{cx + r * .45}" cy="{cy - r * .2}" r="{r * .85}" fill="#2B3A67"/>')


def sky(kind):
    if kind == 'day':
        b = f'<rect width="600" height="600" fill="{SKY}"/>' + sun(300, 230, 80) + f'<rect y="450" width="600" height="150" fill="{GRN}"/><line x1="0" y1="450" x2="600" y2="450" stroke="{INK}" stroke-width="6"/>'
    elif kind == 'noon':
        b = f'<rect width="600" height="600" fill="{SKY}"/>' + sun(300, 140, 80) + f'<rect y="450" width="600" height="150" fill="{GRN}"/><line x1="0" y1="450" x2="600" y2="450" stroke="{INK}" stroke-width="6"/>' + clock_mini(300, 330)
    elif kind == 'afternoon':
        b = f'<rect width="600" height="600" fill="#BFE2F2"/>' + sun(430, 250, 70) + f'<rect y="450" width="600" height="150" fill="{GRN}"/><line x1="0" y1="450" x2="600" y2="450" stroke="{INK}" stroke-width="6"/>'
    elif kind == 'evening':
        b = f'<rect width="600" height="600" fill="#F8B788"/><path d="M180 450 A120 120 0 0 1 420 450 Z" fill="{YEL}" stroke="{INK}" stroke-width="6"/><rect y="450" width="600" height="150" fill="#6F8E5A"/><line x1="0" y1="450" x2="600" y2="450" stroke="{INK}" stroke-width="6"/>'
    elif kind == 'night':
        b = '<rect width="600" height="600" fill="#2B3A67"/>' + moon(300, 240, 90) + star(120, 140, 24) + star(480, 120, 20) + star(500, 330, 16) + star(110, 360, 18) + f'<rect y="470" width="600" height="130" fill="#3F5A47"/>'
    elif kind == 'morning':
        b = f'<rect width="600" height="600" fill="#FDE3B5"/><path d="M180 450 A120 120 0 0 1 420 450 Z" fill="{YEL}" stroke="{INK}" stroke-width="6"/>' + ''.join(
            f'<line x1="{300 + 150 * math.cos(a):.1f}" y1="{450 + 150 * math.sin(a):.1f}" x2="{300 + 190 * math.cos(a):.1f}" y2="{450 + 190 * math.sin(a):.1f}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
            for a in [math.radians(x) for x in range(-170, -9, 20)]) + f'<rect y="450" width="600" height="150" fill="{GRN}"/><line x1="0" y1="450" x2="600" y2="450" stroke="{INK}" stroke-width="6"/>'
    return b


def clock_mini(cx, cy):
    s = f'<circle cx="{cx}" cy="{cy}" r="70" fill="{PALE}" stroke="{INK}" stroke-width="6"/>'
    s += f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 42}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 56}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/>'
    return s


def arrow(x1, y1, x2, y2, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = 24 * math.cos(a), 24 * math.sin(a); px, py = -12 * math.sin(a), 12 * math.cos(a)
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - hx * .5:.1f}" y2="{y2 - hy * .5:.1f}" stroke="{col}" stroke-width="10" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {x2 - hx + px:.1f},{y2 - hy + py:.1f} {x2 - hx - px:.1f},{y2 - hy - py:.1f}" fill="{col}"/>')


def day_strip(n, today, hi, tick_all=False, extra=''):
    b = ''; w = 100; x0 = (600 - n * w) / 2
    for i in range(n):
        fill = YEL if i == hi else (GRY if i == today and today != hi else PALE)
        b += rect(x0 + i * w + 6, 240, w - 12, 140, fill, 14)
        b += f'<rect x="{x0 + i * w + 6}" y="240" width="{w - 12}" height="36" rx="12" fill="{BLUE}" stroke="{INK}" stroke-width="4"/>'
        if tick_all or i == hi:
            b += f'<path d="M{x0 + i * w + 30} 330 l16 18 l30 -34" stroke="{GRN}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(b + extra)


def blocks(letters):
    cols = [BLUE, ORG, GRN, RED, YEL]; n = len(letters); w = 120; x0 = (600 - n * (w + 12) + 12) / 2; b = ''
    for i, ch in enumerate(letters):
        b += rect(x0 + i * (w + 12), 230, w, w, cols[i % 5], 18) + text(x0 + i * (w + 12) + w / 2, 230 + w / 2 + 26, ch, 80, '#FFFFFF')
    return svg(b)


ORD = {'1st': 1, '2nd': 2, '3rd': 3, '4th': 4, '5th': 5, '8th': 8}
WD = {'Monday': 0, 'Tuesday': 1, 'Wednesday': 2, 'Thursday': 3, 'Friday': 4, 'Saturday': 5}
MO = {'January': 1, 'March': 3, 'June': 6, 'October': 10, 'December': 12}
tiles = {}
for k, v in ORD.items(): tiles[k] = queue(8 if v == 8 else 5, v)
tiles['31st'] = calendar_page(31, 5)
for k, v in WD.items(): tiles[k] = week_strip(v)
for k, v in MO.items(): tiles[k] = month_grid(v)
tiles['month'] = calendar_page(None, 5)
tiles['year'] = month_grid(None)
tiles['week'] = week_strip(-1)
tiles['date'] = calendar_page(14, 5)
tiles['what date'] = calendar_page(14, 5, text(300, 158, '?', 90, '#FFFFFF'))
tiles["o'clock"] = clock(3, 0)
tiles['time'] = clock(10, 10)
tiles['minutes'] = clock(12, 25, wedge=25)
tiles['zero'] = svg(f'<circle cx="300" cy="300" r="190" fill="{PALE}" stroke="{INK}" stroke-width="10"/>' + text(300, 380, '0', 260, RED) )
tiles['noon'] = svg(sky('noon'))
tiles['afternoon'] = svg(sky('afternoon'))
tiles['evening'] = svg(sky('evening'))
tiles['night'] = svg(sky('night'))
tiles['at night'] = svg(sky('night'))
tiles['in the day'] = svg(sky('day'))
tiles['every day'] = day_strip(5, -1, -1, True)
tiles['yesterday'] = day_strip(3, 1, 0, False, arrow(420, 450, 180, 450, RED)).replace('fill="#E7DCCF"', 'fill="#E7DCCF"')
tiles['tomorrow morning'] = svg(sky('morning') + arrow(110, 120, 490, 120, RED))
tiles['tomorrow is Wednesday'] = day_strip(3, 0, 1, False, arrow(180, 450, 420, 450, RED))
tiles['Saturday morning'] = week_strip(5, sun(300, 135, 45))
tiles['alphabet'] = blocks('ABC')
tiles['spell'] = blocks('CAT')
miss = [p for p in PROG if p not in tiles]
assert not miss, miss
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 600, 'height': 600})
    for name, s in tiles.items():
        pg.set_content(f'<html><body style="margin:0">{s}</body></html>'); pg.wait_for_timeout(60)
        png = f'{OUT}/{slug(name)}.png'; pg.screenshot(path=png)
        Image.open(png).convert('RGB').save(f'{OUT}/{slug(name)}.webp', quality=88); os.remove(png)
    b.close()
print('đã dựng', len(tiles), 'thẻ ->', OUT)
