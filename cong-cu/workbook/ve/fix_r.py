# -*- coding: utf-8 -*-
"""Sửa nhỏ bằng phần mềm: vẽ kim đồng hồ 7:00 (R2, R7), xoá chữ z z (R3). Không gọi API."""
import numpy as np, math
from PIL import Image, ImageDraw
def clock(path_in, path_out, box, wipe=True):
    im = Image.open(path_in).convert('RGB'); a = np.asarray(im).astype(int)
    x0, y0, x1, y1 = box; sub = a[y0:y1, x0:x1]
    blue = (sub[..., 2] > 150) & (sub[..., 0] < 130) & (sub[..., 1] > 80) & (sub[..., 1] < 160)
    ys, xs = np.nonzero(blue); bx0, bx1, by0, by1 = xs.min() + x0, xs.max() + x0, ys.min() + y0, ys.max() + y0
    cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2; R = (bx1 - bx0 + by1 - by0) / 4     # bán kính ngoài vành xanh
    Ri = R * 0.80                                                                # mặt trắng bên trong
    S = 4; w, h = im.size; big = im.resize((w * S, h * S), Image.LANCZOS); d = ImageDraw.Draw(big)
    if wipe:
        r0 = Ri * 0.66 * S; d.ellipse([(cx * S - r0), (cy * S - r0), (cx * S + r0), (cy * S + r0)], fill=(250, 250, 250))
    ink = (52, 40, 40)
    def hand(deg, L, wd):
        t = math.radians(deg); ex = cx * S + math.sin(t) * L * S; ey = cy * S - math.cos(t) * L * S
        d.line([(cx * S, cy * S), (ex, ey)], fill=ink, width=int(wd * S))
        for px, py in ((cx * S, cy * S), (ex, ey)): d.ellipse([px - wd * S / 2, py - wd * S / 2, px + wd * S / 2, py + wd * S / 2], fill=ink)
    hand(210, Ri * 0.50, Ri * 0.085)     # kim giờ chỉ số 7
    hand(0, Ri * 0.74, Ri * 0.055)       # kim phút chỉ số 12
    d.ellipse([cx * S - Ri * .09 * S, cy * S - Ri * .09 * S, cx * S + Ri * .09 * S, cy * S + Ri * .09 * S], fill=(200, 40, 40))
    big.resize((w, h), Image.LANCZOS).save(path_out); print(path_in, 'tâm', round(cx), round(cy), 'R', round(R))
clock('cells/R/R2.png', 'cells/R/R2_fix.png', (330, 20, 520, 190))
clock('cells/R/R7.png', 'cells/R/R7_fix.png', (330, 20, 520, 230))
# R3: xoá chữ "z z" bằng mảng tường sạch ngay phía trên
im = Image.open('cells/R/R3.png').convert('RGB'); a = np.asarray(im).copy()
sub = a[190:275, 405:475]; print('vùng z', sub.reshape(-1, 3).mean(0).round())
src = a[110:195, 405:475].copy(); a[190:275, 405:475] = src
Image.fromarray(a).save('cells/R/R3_fix.png')
