# -*- coding: utf-8 -*-
"""Đổi ô tranh đã duyệt sang webp trong kho: python3 prep.py A1 A2 ...   (ưu tiên bản *_fix.png nếu có)"""
import sys, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); DEST = '/home/claude/canopy/cong-cu/workbook/story'
os.makedirs(DEST, exist_ok=True)
for c in sys.argv[1:]:
    k = c[0]; d = os.path.join(HERE, 'cells', k)
    src = next((p for p in (os.path.join(d, c + '_fix.png'), os.path.join(d, c + '.png')) if os.path.exists(p)), None)
    if not src: print('thiếu', c); continue
    im = Image.open(src).convert('RGB'); w, h = im.size; m = min(w, h)
    im = im.crop(((w - m) // 2, (h - m) // 2, (w - m) // 2 + m, (h - m) // 2 + m)).resize((640, 640), Image.LANCZOS)
    out = os.path.join(DEST, c + '.webp'); im.save(out, 'WEBP', quality=86, method=6)
    print(c, os.path.basename(src), os.path.getsize(out) // 1024, 'KB')
