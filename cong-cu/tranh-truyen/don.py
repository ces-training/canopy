# -*- coding: utf-8 -*-
"""Dọn chữ lạ trong vài ô bằng phần mềm (0 đồng) rồi xuất webp 800 px vào tai-nguyen/canh/{tr,tu}/. Toạ độ theo ô 644 px.  python3 don.py"""
import cv2, numpy as np, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); a = sys.argv; sys.argv = ['x']; import ve, gan; sys.argv = a
O = os.path.join(ve.LV, 'o'); G = os.path.join(H, '..', '..')
def mo(im, x0, y0, x1, y1, dieu, r=5, no=5):
    k = im.shape[0] / 644; X0, Y0, X1, Y1 = (int(v * k) for v in (x0, y0, x1, y1)); z = im[Y0:Y1, X0:X1]; g = z.astype(int).sum(2) / 3
    m = np.zeros(im.shape[:2], np.uint8); m[Y0:Y1, X0:X1] = dieu(z, g).astype(np.uint8) * 255; m2 = cv2.dilate(m, np.ones((no, no), np.uint8)); c = np.zeros_like(m); c[Y0:Y1, X0:X1] = 1
    return cv2.inpaint(im, m2 * c, r, cv2.INPAINT_TELEA)
def vien(im):
    """cắt mép trắng còn sót (tờ có viền ngoài), tối đa 3% mỗi cạnh"""
    h = im.shape[0]; t = [0, 0, 0, 0]; tr = lambda a: (a.min(1) > 236).mean() > .9
    for c, f in enumerate((lambda i: im[i], lambda i: im[h - 1 - i], lambda i: im[:, i], lambda i: im[:, h - 1 - i])):
        while t[c] < h * .03 and tr(f(t[c])): t[c] += 1
        if t[c]: t[c] += 3
    z = im[t[0]:h - t[1], t[2]:h - t[3]]; m = min(z.shape[:2]); y, x = (z.shape[0] - m) // 2, (z.shape[1] - m) // 2; return z[y:y + m, x:x + m]
toi = lambda n: (lambda z, g: g < n)
def sua(k, im):
    s = im.shape[0] / 644
    if k == '53.1/a':
        for b in ((132, 396, 216, 430), (240, 412, 294, 444), (150, 471, 202, 500), (242, 484, 292, 514), (138, 555, 216, 586), (246, 566, 292, 596), (346, 440, 426, 472), (442, 425, 514, 455), (358, 562, 410, 596), (424, 549, 524, 582)): im = mo(im, *b, toi(190), 4, 7)
    elif k == '52.0/b':
        y0, y1, x0, x1 = int(88 * s), int(208 * s), int(236 * s), int(408 * s)
        for y in range(y0, y1):
            xa = x0 if y < 178 * s else int(296 * s); L, R = im[y, xa - 3:xa].mean(0), im[y, x1:x1 + 3].mean(0); t = np.linspace(0, 1, x1 - xa)[:, None]
            if abs(L - R).sum() > 60: L = R = im[y0 - 4, x0 + 20].astype(float)
            im[y, xa:x1] = L * (1 - t) + R * t
    elif k == '51.0/a':
        c = (int(462.5 * s), int(123 * s)); cv2.circle(im, c, int(46 * s), tuple(int(v) for v in im[int(100 * s), int(440 * s)]), -1, cv2.LINE_AA); d = (45, 40, 50)
        cv2.line(im, c, (c[0], c[1] - int(44 * s)), d, int(3 * s), cv2.LINE_AA); cv2.line(im, c, (c[0], c[1] - int(27 * s)), d, int(6 * s), cv2.LINE_AA); cv2.circle(im, c, int(5 * s), d, -1, cv2.LINE_AA)
    elif k == '22.0/a':
        q = (np.array([(274, 306), (340, 318), (334, 350), (268, 338)]) * s).astype(np.int32); cv2.fillPoly(im, [q], (70, 190, 245), cv2.LINE_AA)
    elif k == '22.0/b': 
        for q in ([(246, 400), (313, 412), (310, 429), (243, 416)], [(224, 478), (288, 490), (285, 505), (221, 494)]):   # khung nghiêng theo bìa sách, chừa viền
            q = (np.array(q) * s).astype(np.int32); cv2.fillPoly(im, [q], tuple(int(v) for v in np.median(im[int(455 * s):int(465 * s), int(232 * s):int(238 * s)].reshape(-1, 3), 0)), cv2.LINE_AA)
    elif k == '37.0/b': im = mo(im, 380, 384, 416, 410, lambda z, g: g > 185, 5, 7)
    elif k == 'tu/store': im = mo(im, 120, 92, 520, 142, toi(200), 5, 9)
    elif k == '1.1/b':   # Bông chưa thấy bút: xoá cây bút trên bàn
        m = np.zeros(im.shape[:2], np.uint8); k8 = im.shape[0] / 800; cv2.fillPoly(m, [(np.array([(141, 740), (176, 734), (243, 644), (243, 613), (194, 613), (141, 700)]) * k8).astype(np.int32)], 255)
        for y in np.where(m.any(1))[0]: im[y, m[y] > 0] = (im[y, int(246 * k8):int(251 * k8)] if y < 634 * k8 else im[y, int(131 * k8):int(137 * k8)]).mean(0)
    elif k == '57.1/a':   # truyện nói bốn cái bánh, máy vẽ ba: chép cái trên cùng chồng thêm một cái
        m = np.zeros(im.shape[:2], np.uint8); f = lambda x, y: (int(290 + x / 4), int(450 + y / 4))
        cv2.ellipse(m, f(517, 327), (48, 20), 0, 0, 360, 255, -1); cv2.ellipse(m, f(517, 424), (48, 20), 0, 0, 360, 255, -1); a, b = f(327, 327), f(707, 424); m[a[1]:b[1], a[0]:b[0]] = 255
        d = 27; g = im.copy(); M = np.float32([[1, 0, 2], [0, 1, -d]]); h = im.shape[:2]; t = cv2.warpAffine(g, M, h); mm = cv2.GaussianBlur(cv2.warpAffine(m, M, h), (3, 3), 0)[:, :, None] / 255.; im = (im * (1 - mm) + t * mm).astype(np.uint8)
    return im
if __name__ == '__main__':
    C = ve.doc()[1]
    for k in (sys.argv[1:] or C):
        im = cv2.imread(os.path.join(O, k.replace('/', '-') + '.png')); im = vien(sua(k, im)); m = int(im.shape[0] * .004); im = im[m:-m, m:-m]
        f = os.path.join(G, gan.tep(k)); os.makedirs(os.path.dirname(f), exist_ok=True); cv2.imwrite(f, cv2.resize(im, (800, 800), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 82])
