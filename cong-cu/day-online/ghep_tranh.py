"""Ghép tranh có sẵn thành cảnh vị trí (gấu trong hộp, mèo trên cây…) để tranh khớp đúng câu. Không vẽ mới, không tốn tiền."""
import os
from PIL import Image, ImageDraw, ImageFilter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
NEN = (253, 242, 230); T = 'tai-nguyen/'; RA = T + 'cp/tu/'
def mo(k, tol=26):
    im = Image.open(f'{T}{k}.webp')
    if im.mode == 'RGBA' and im.getpixel((2, 2))[3] == 0: r = im
    else:
        im = im.convert('RGB'); m = im.copy(); D = (255, 0, 255)
        w, h = im.size
        for p in [(1, 1), (w - 2, 1), (1, h - 2), (w - 2, h - 2), (w // 2, 1), (1, h // 2), (w - 2, h // 2), (w // 2, h - 2)]:
            if m.getpixel(p) != D: ImageDraw.floodfill(m, p, D, thresh=tol)
        a = Image.new('L', im.size, 255); pa, pm = a.load(), m.load()
        for y in range(h):
            for x in range(w):
                if pm[x, y] == D: pa[x, y] = 0
        r = im.convert('RGBA'); r.putalpha(a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.7)))
    return r.crop(r.getchannel('A').point(lambda v: 255 if v > 60 else 0).getbbox())
def co(i, w): return i.resize((w, round(i.height * w / i.width)), Image.LANCZOS)
def nen(k=None): return Image.open(f'{T}{k}.webp').convert('RGBA').resize((600, 600)) if k else Image.new('RGBA', (600, 600), NEN + (255,))
def dan(B, i, cx, day): B.alpha_composite(i, (round(cx - i.width / 2), round(day - i.height)))
def luu(B, t): B.convert('RGB').save(f'{RA}{t}.webp', quality=88)
gau, meo, cho = mo('cp/tu/teddy'), mo('nhan-vat/pets_meo_ngoi_a'), mo('nhan-vat/pets_cun_ngoi_a')
bong = Image.new('RGBA', (400, 400)); d = ImageDraw.Draw(bong); d.ellipse((6, 6, 394, 394), fill=(214, 48, 44, 255), outline=(96, 24, 20, 255), width=9); d.ellipse((95, 70, 180, 130), fill=(255, 190, 180, 255))
kin = mo('cp/tu/box')
def hop(vat, w, ten):
    B = nen(); x0, x1, y, h = 130, 470, 300, 230; V = (92, 58, 34, 255); D = ImageDraw.Draw(B)
    D.ellipse((100, 510, 500, 560), fill=(236, 217, 198, 255)); D.polygon([(x0, y), (x0 + 60, y - 60), (x1 - 60, y - 60), (x1, y)], fill=(150, 104, 66, 255), outline=V, width=6)
    dan(B, co(vat, w), 300, 400); D = ImageDraw.Draw(B)
    D.rectangle((x0, y, x1, y + h), fill=(212, 160, 108, 255), outline=V, width=7); D.polygon([(x0, y), (x0 - 62, y + 58), (x0 + 6, y + 74), (x0 + 6, y)], fill=(226, 178, 128, 255), outline=V, width=6); D.polygon([(x1, y), (x1 + 62, y + 58), (x1 - 6, y + 74), (x1 - 6, y)], fill=(226, 178, 128, 255), outline=V, width=6)
    luu(B, ten)
hop(bong, 210, 'ball_in_the_box'); hop(gau, 260, 'teddy_in_the_box')
B = nen(); k = co(kin, 380); dan(B, k, 300, 560); dan(B, co(bong, 170), 290, 560 - k.height + 62); luu(B, 'ball_on_the_box')
g = mo('tranh/chair'); B = nen(); g = co(g, 380); dan(B, g, 300, 575); dan(B, co(gau, 135), 300, 572); luu(B, 'teddy_under_the_chair')
B = nen(); dan(B, co(mo('tranh/sofa'), 270), 142, 470); dan(B, co(mo('tranh/bed'), 270), 462, 480); dan(B, co(gau, 130), 300, 545); luu(B, 'teddy_between')
B = nen('cp/tu/in_the_tree'); dan(B, co(meo, 238), 330, 400); luu(B, 'cat_in_the_tree')
B = nen('cp/tu/river'); dan(B, co(meo, 180), 160, 560); luu(B, 'cat_next_to_the_river')
B = nen('cp/tu/floor'); dan(B, co(cho, 250), 300, 545); luu(B, 'dog_on_the_floor')
B = nen('tranh/forest'); dan(B, co(mo('cp/tu/house'), 380), 300, 585); luu(B, 'house_and_trees')
B = nen(); D = ImageDraw.Draw(B); import math
D.ellipse((60, 60, 540, 540), fill=(255, 252, 245, 255), outline=(110, 66, 38, 255), width=26)
for i in range(12):
    a = math.pi * i / 6; D.ellipse((300 + 190 * math.sin(a) - 9, 300 - 190 * math.cos(a) - 9, 300 + 190 * math.sin(a) + 9, 300 - 190 * math.cos(a) + 9), fill=(50, 40, 36, 255))
for h, l, w in ((math.pi / 3, 115, 18), (0, 165, 13)): D.line((300, 300, 300 + l * math.sin(h), 300 - l * math.cos(h)), fill=(50, 40, 36, 255), width=w)
D.ellipse((284, 284, 316, 316), fill=(50, 40, 36, 255)); luu(B, 'two_o_clock')
# ---- đợt 2: khớp câu mẫu ----
ngua, cuu, lon = mo('tranh/horse'), mo('cp/tu/sheep', 14), mo('cp/tu/pig', 20); be = {k: mo(f'nhan-vat/kids_{k}_a') for k in ('bong', 'leo', 'anna')}
B = nen(); dan(B, co(mo('tranh/bed'), 520), 300, 560); dan(B, co(meo, 190), 325, 440); luu(B, 'cat_on_the_bed')
bc = Image.open(T + 'qua/gift_but_chi.webp').convert('RGBA'); a = bc.getchannel('A'); B = nen(); p = bc.crop((0, 0, bc.width // 2, bc.height)); p = p.crop(p.getchannel('A').getbbox()); dan(B, p.resize((round(p.width * 520 / p.height), 520), Image.LANCZOS), 300, 565); luu(B, 'one_pencil')
B = nen('cp/tu/painting'); b = be['bong']; dan(B, b.resize((round(b.width * 430 / b.height), 430), Image.LANCZOS), 130, 575); luu(B, 'bong_painting')
B = nen('cp/tu/in_the_barn'); dan(B, co(ngua, 330), 300, 520); luu(B, 'horse_in_the_barn')
B = nen(); c = co(cuu, 520); dan(B, c.resize((300, c.height), Image.LANCZOS), 300, 545); luu(B, 'thin_sheep')
from PIL import ImageEnhance
x = ngua.getchannel('A'); g = ImageEnhance.Color(ngua.convert('RGB')).enhance(.18); g = ImageEnhance.Brightness(g).enhance(1.35).convert('RGBA'); g.putalpha(x); B = nen(); dan(B, co(g, 470), 300, 560); luu(B, 'old_horse')
B = nen(); dan(B, co(mo('cp/tu/mat', 20), 560), 300, 580); dan(B, co(lon, 330), 300, 470); luu(B, 'pig_on_the_mat')
B = nen(); D = ImageDraw.Draw(B); D.line((20, 430, 580, 430), fill=(168, 128, 88, 255), width=8)
for i, (v, w) in enumerate(((lon, 160), (ngua, 180), (cuu, 165))): dan(B, co(v, w), 105 + i * 195, 425)
luu(B, 'pig_horse_sheep')
def cay(D, x, y, k=1):
    V = (74, 46, 28, 255); D.polygon([(x - 34 * k, y), (x - 22 * k, y - 230 * k), (x + 22 * k, y - 230 * k), (x + 34 * k, y)], fill=(150, 98, 58, 255), outline=V, width=round(7 * k))
    O = [(-115, -300, 105), (115, -300, 105), (0, -250, 110), (-70, -400, 100), (70, -400, 100), (0, -330, 130)]
    for a, b, r in O: D.ellipse((x + (a - r) * k - 7 * k, y + (b - r) * k - 7 * k, x + (a + r) * k + 7 * k, y + (b + r) * k + 7 * k), fill=V)
    for a, b, r in O: D.ellipse((x + (a - r) * k, y + (b - r) * k, x + (a + r) * k, y + (b + r) * k), fill=(111, 172, 78, 255))
    for a, b, r in ((-60, -420, 45), (60, -340, 40), (-110, -300, 34)): D.ellipse((x + (a - r) * k, y + (b - r) * k, x + (a + r) * k, y + (b + r * .6) * k), fill=(142, 198, 104, 255))
B = nen(); D = ImageDraw.Draw(B); D.ellipse((60, 520, 540, 590), fill=(206, 226, 170, 255)); cay(D, 300, 560); luu(B, 'big_tree')
B = nen(); dan(B, co(mo('cp/tu/stone', 16), 500), 300, 575); dan(B, co(mo('tranh/frog'), 230), 300, 390); luu(B, 'frog_on_the_stone')
B = nen('tranh/forest')
for k, x in (('leo', 215), ('anna', 390)): b = be[k]; dan(B, b.resize((round(b.width * 330 / b.height), 330), Image.LANCZOS), x, 585)
luu(B, 'walk_through_the_trees')
B = nen(); D = ImageDraw.Draw(B); D.ellipse((80, 535, 520, 590), fill=(236, 217, 198, 255)); dan(B, co(bong, 190), 390, 560); b = be['bong']; dan(B, b.resize((round(b.width * 520 / b.height), 520), Image.LANCZOS), 275, 575); luu(B, 'ball_behind_me')
B = nen(); D = ImageDraw.Draw(B); D.ellipse((60, 535, 540, 590), fill=(236, 217, 198, 255)); dan(B, b.resize((round(b.width * 520 / b.height), 520), Image.LANCZOS), 205, 575); dan(B, co(meo, 190), 430, 572); luu(B, 'cat_next_to_me')
B = nen(); D = ImageDraw.Draw(B); D.rectangle((0, 540, 600, 600), fill=(222, 178, 130, 255)); l = be['leo']; dan(B, l.resize((round(l.width * 400 / l.height), 400), Image.LANCZOS), 420, 565); g = Image.open(T + 'tranh/door.webp').convert('RGBA'); g = g.crop((int(g.width * .16), int(g.height * .05), int(g.width * .84), int(g.height * .985))); dan(B, g.resize((round(g.width * 520 / g.height), 520), Image.LANCZOS), 235, 570); luu(B, 'leo_behind_the_door')
B = Image.new('RGBA', (600, 600), (28, 42, 92, 255)); D = ImageDraw.Draw(B)
for r, c in ((235, (44, 60, 118)), (205, (70, 84, 140))): D.ellipse((300 - r, 290 - r, 300 + r, 290 + r), fill=c + (255,))
D.ellipse((130, 120, 470, 460), fill=(255, 226, 122, 255), outline=(236, 190, 70, 255), width=8)
for x, y, r in ((230, 230, 30), (360, 330, 40), (340, 200, 18), (250, 370, 22)): D.ellipse((x - r, y - r, x + r, y + r), fill=(246, 208, 96, 255))
for x, y in ((60, 80), (540, 110), (500, 520), (80, 480), (300, 40)): D.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 244, 200, 255))
luu(B, 'full_moon')
