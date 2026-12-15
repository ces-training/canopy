"""Cắt các tờ 3x3 theo viền trắng thành ô 600x600 webp đặt tên theo bang_ghep_tranh.json; làm ảnh soi từng tờ (kèm số ô).
python3 -I cat_tranh.py"""
import json, glob, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
OUT = f'{K}/tranh_lai_cat'; SOI = f'{K}/tranh_lai_soi'
os.makedirs(OUT, exist_ok=True); os.makedirs(SOI, exist_ok=True)
NAMES=['beijing_a','beijing_b','beijing_c','in_front_of_me_a','in_front_of_me_b','in_front_of_me_c','chinese_a','chinese_b','chinese_c']
G=[{'sheet':'C1R01','pos':i+1,'file':n} for i,n in enumerate(NAMES)]
by = {}
for g in G: by.setdefault(g['sheet'], []).append(g)
FONT = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 46)


def runs(frac, thr=.9):
    r = []; s = None
    for i, v in enumerate(frac):
        if v > thr and s is None: s = i
        if v <= thr and s is not None: r.append((s, i - 1)); s = None
    if s is not None: r.append((s, len(frac) - 1))
    return r


def bounds(frac, n):
    rs = [r for r in runs(frac) if 6 <= r[1] - r[0] + 1 <= 90 and 150 < (r[0] + r[1]) / 2 < len(frac) - 150]
    if len(rs) == 2:
        cuts = [(0, rs[0][0]), (rs[0][1] + 1, rs[1][0]), (rs[1][1] + 1, len(frac))]
        return cuts, True
    t = len(frac) / 3
    return [(int(i * t) + 12, int((i + 1) * t) - 12) for i in range(3)], False


stat = {}
for f in sorted(glob.glob(f'{K}/tranh_lai/*/C1R*.jpg')):
    sid = os.path.basename(f)[:-4]
    im = Image.open(f).convert('RGB'); a = np.asarray(im).astype(np.int16)
    white = (a > 246).all(axis=2)
    cx, okx = bounds(white.mean(axis=0), 3); cy, oky = bounds(white.mean(axis=1), 3)
    stat[sid] = [im.size, okx, oky]
    soi = im.copy(); d = ImageDraw.Draw(soi)
    for g in by[sid]:
        r, c = divmod(g['pos'] - 1, 3)
        x0, x1 = cx[c]; y0, y1 = cy[r]
        ins = 3
        for ins in (3, 9, 15, 22, 30):          # ô có khung bo góc/viền do máy tự vẽ: lấy sát hơn để mất viền và góc trắng
            raw = im.crop((x0 + ins, y0 + ins, x1 - ins, y1 - ins))
            arr = np.asarray(raw).astype(np.int16); h, w = arr.shape[:2]
            corners = [arr[:12, :12], arr[:12, w - 12:], arr[h - 12:, :12], arr[h - 12:, w - 12:]]
            border = [arr[:3, w // 4:3 * w // 4], arr[h - 3:, w // 4:3 * w // 4]]
            white_corner = any((c > 247).all(axis=2).mean() > .3 for c in corners)
            dark_edge = any((b.max(axis=2) < 110).mean() > .25 for b in border)
            if not (white_corner or dark_edge): break
        stat[sid].append(ins)
        cell = raw.resize((600, 600), Image.LANCZOS)
        cell.save(f'{OUT}/{g["file"]}.webp', quality=88)
        d.rectangle((x0 + 4, y0 + 4, x0 + 62, y0 + 62), fill='black'); d.text((x0 + 10, y0 + 6), str(g['pos']), font=FONT, fill='white')
    soi.resize((1400, 1400), Image.LANCZOS).save(f'{SOI}/{sid}.jpg', quality=80)
print('tờ', len(stat), '| không thấy viền chuẩn:', [s for s, v in stat.items() if not (v[1] and v[2])])
print('kích thước', set(tuple(v[0]) for v in stat.values()))
print('ô đã cắt', len(os.listdir(OUT)))
print('tờ có ô phải cắt sát (khung/góc trắng):', {s: v[3:].count(3) for s, v in stat.items() if max(v[3:]) > 3})
