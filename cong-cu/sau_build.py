# -*- coding: utf-8 -*-
"""Áp các sửa đã được chị Duyên duyệt lên canopy-data.js SAU khi chạy build_canopy.py.
Chạy được nhiều lần: chỗ nào đã sửa thì bỏ qua. canopy-data.js do build_canopy.py sinh ra, nên mọi sửa tay đặt ở đây để không mất khi dựng lại.
    python3 cong-cu/sau_build.py            (chạy ở gốc kho)
1) pinyin 一月: yí yuè -> yīyuè (chị duyệt 17/12/2026, CC-CEDICT)
2) 5 câu truyện tiếng Trung đang nói Xiaomei trong khi lời Anh nói Leo: đổi chữ, pinyin và giọng sang Leo (chị chọn 18/12/2026)
2b) hình đại diện người nói Xiaomei -> Leo ở bản Trung của ngày 1, 3, 11, 13, 37 cho khớp bản Anh
3) tranh cảnh Unit 1 (ngày 5–12) thay tranh nền chung ls_class.webp (chị duyệt 18/12/2026, trần 0,50 USD)
4) sửa nhẹ truyện ngày 9 (khung 3 thêm lý do "Oh no!", khung 4 chỉ còn câu bánh) và ngày 7 (khung 1 đếm đủ tháng cho khớp lời Trung), chị duyệt 19/12/2026;
   giọng mới do cong-cu/lo-dot1/sua_ngay7_ngay9.py thu và ghép
5) gia đình khớp nhau (chị duyệt 28/12/2026): ngày 53 Bông có anh trai (không phải chị gái); ngày 110 bố Anna là bác sĩ (mẹ là cô giáo như ngày 54–55)
6) tranh cho mọi truyện (cong-cu/tranh-truyen/canh.txt) và cho các từ chưa có hình (tu.txt); 12 câu Trung chưa có giọng"""
import json, os, hashlib, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'canopy-data.js')
s = open(P, encoding='utf8').read(); i = s.index('window.SD=') + 10
SD, n = json.JSONDecoder().raw_decode(s[i:]); head, tail = s[:i], s[i + n:]
stat = {'yiyue': 0, 'ten_leo': 0, 'who_leo': 0, 'yi_thu': 0, 'tranh': 0, 'ngay9': 0, 'ngay7': 0}
def fid(t): return 'zh_' + hashlib.md5(('zh:' + t).encode()).hexdigest()[:10]
def has(p):
    if not os.path.exists(os.path.join(ROOT, p)): sys.exit('Thiếu file ' + p)
# ---- 1) 一月
def walk(o, f):
    if isinstance(o, dict):
        f(o)
        for v in list(o.values()): walk(v, f)
    elif isinstance(o, list):
        for v in o: walk(v, f)
def yiyue(o):
    if o.get('zh') == '一月' and o.get('py') == 'yí yuè': o['py'] = 'yīyuè'; stat['yiyue'] += 1
    for k, v in list(o.items()):
        if isinstance(v, str) and 'Yí yuè, èryuè' in v: o[k] = v.replace('Yí yuè, èryuè', 'Yīyuè, èryuè'); stat['yiyue'] += 1
walk(SD, yiyue)
# ---- 2) Xiaomei -> Leo
CAU = ['Xiaomei，你好！这是我的朋友Bông。', '星期一？老师好！大家好！星期二，我去见我的朋友Xiaomei。', '太好了！星期天见，Xiaomei！',
       '周末，Bông和Xiaomei在游泳池边玩。星期天，他们去看猴子。太好了！', 'Xiaomei，告诉我今天几月几号。']
MOI = {c: c.replace('Xiaomei', 'Leo') for c in CAU}
for c, m in MOI.items(): has(f'tai-nguyen/cp/giong/{fid(m)}.mp3')
def ten(o):
    z = o.get('zh')
    if z in MOI:
        o['zh'] = MOI[z]
        if o.get('py'): o['py'] = o['py'].replace('Xiaomei', 'Leo')
        o['a_zh'] = f'tai-nguyen/cp/giong/{fid(MOI[z])}.mp3'; stat['ten_leo'] += 1
walk(SD, ten)
def ten_map(o):                      # bảng chữ -> file giọng: "zh:<câu>": đường dẫn
    for c, m in MOI.items():
        if 'zh:' + c in o:
            o.pop('zh:' + c); o['zh:' + m] = f'tai-nguyen/cp/giong/{fid(m)}.mp3'; stat['ten_leo'] += 1
walk(SD, ten_map)
# ---- 2b) hình đại diện người nói: bản Trung còn who='xiaomei' trong khi bản Anh của cùng truyện là 'leo' (ngày 1, 3, 11, 13, 37)
for d in (1, 3, 11, 13, 37):
    for st in SD['days'][str(d)]['steps']:
        if st.get('type') != 'truyen' or not st.get('scenes_zh'): continue
        if not any(x.get('who') == 'leo' for x in st.get('scenes_en', [])): sys.exit(f'ngày {d}: bản Anh không có Leo, không đổi who')
        for x in st['scenes_zh']:
            if x.get('who') == 'xiaomei': x['who'] = 'leo'; stat['who_leo'] += 1
if 'leo' not in SD['who']: sys.exit('SD.who thiếu leo')
# ---- 2c) pinyin tên thứ: 星期一 viết xīngqīyī (CC-CEDICT: Xing1 qi1 yi1); dữ liệu web có 2 chỗ "Xīngqīyí" (trước 到, 下午). Chỉ sửa chữ pinyin, không đụng giọng
import re as _re
def yi_thu(o):
    for k, v in list(o.items()):
        if isinstance(v, str) and _re.search(r'[Xx]īngqīyí', v):
            o[k] = _re.sub(r'([Xx])īngqīyí', r'\1īngqīyī', v); stat['yi_thu'] += 1
walk(SD, yi_thu)
# ---- 3) tranh cảnh
DIR = 'tai-nguyen/canh/u1/sc_'
IMG = {5: {'scenes': 'A1 A2 A3'}, 6: {'scenes': 'A4 A5 A6 A8'}, 7: {'scenes': 'A9 A9 B2 B3 B4'}, 8: {'scenes': 'R1 R5 B7 B8'},
       9: {'scenes': 'R3 R2 R4 C3'}, 10: {'scenes_en': 'C4 A7 C6', 'scenes_zh': 'C4 A7'},
       11: {'scenes_en': 'A1 R1 R5 R3 R2 R4', 'scenes_zh': 'A1 A1 R1 R5 R3 R2 R4'}, 12: {'scenes': 'A1 R1 R5 B3 B4 R3 R2 R4'}}
for d, spec in IMG.items():
    st = [x for x in SD['days'][str(d)]['steps'] if x['type'] == 'truyen'] if isinstance(SD['days'], dict) and str(d) in SD['days'] else None
    if st is None: sys.exit(f'không thấy ngày {d}')
    st = st[0]
    for key, cells in spec.items():
        cells = cells.split(); sc = st[key]
        if len(sc) != len(cells): sys.exit(f'ngày {d} {key}: {len(sc)} cảnh nhưng {len(cells)} tranh')
        for x, c in zip(sc, cells):
            p = f'{DIR}{c}.webp'; has(p)
            if x['img'] != p: x['img'] = p; stat['tranh'] += 1
# ---- 4) ngày 9 và ngày 7
def fidl(l, t): return f"{l}_{hashlib.md5((l + ':' + t).encode()).hexdigest()[:10]}"
G = 'tai-nguyen/cp/giong/'
def gp(l, t): p = f'{G}{fidl(l, t)}.mp3'; has(p); return p
def setv(o, **kw):
    ch = 0
    for k, v in kw.items():
        if o.get(k) != v: o[k] = v; ch += 1
    return ch
D9_P3_EN, D9_P3_ZH = "Seven o'clock? Oh no! Five minutes, Bông! Time for school!", '七点？哎呀！还有五分钟，Bông！该去学校了！'
D9_P4_EN, D9_P4_ZH = "At twelve o'clock, we have some cake.", '十二点，我们吃蛋糕。'
D9_MOM_EN = 'Five minutes, Bông! Time for school!'
D7_EN = "Let's count the months! January, February, March… December."
OLD9 = "Five minutes, Bông! At twelve o'clock, we have some cake."
OLD7 = "Let's count the months! January, March, June, October, December…"
d9 = SD['days']['9']['steps']; t9 = [x for x in d9 if x['type'] == 'truyen'][0]; c9 = [x for x in d9 if x['type'] == 'cham' and any(OLD9 == q['say']['t'] or D9_MOM_EN == q['say']['t'] for q in x['qs'])][0]
if t9['scenes'][2]['img'].endswith('sc_R4.webp') and t9['scenes'][3]['img'].endswith('sc_C3.webp'):
    stat['ngay9'] += setv(t9['scenes'][2], en=D9_P3_EN, zh=D9_P3_ZH, py='Qī diǎn? Āiyā! Hái yǒu wǔ fēnzhōng, Bông! Gāi qù xuéxiào le!', a_en=gp('en', D9_P3_EN), a_zh=gp('zh', D9_P3_ZH))
    stat['ngay9'] += setv(t9['scenes'][3], en=D9_P4_EN, zh=D9_P4_ZH, py="Shí'èr diǎn, wǒmen chī dàngāo.", a_en=f'{G}en_c4abff4b60.mp3', a_zh=f'{G}zh_faa1c78dea.mp3', who='nam')
    has(f'{G}en_c4abff4b60.mp3'); has(f'{G}zh_faa1c78dea.mp3')
else: sys.exit('ngày 9: thứ tự tranh cảnh không như dự kiến')
for q in c9['qs']:
    if q['say']['t'] in (OLD9, D9_MOM_EN): stat['ngay9'] += setv(q['say'], t=D9_MOM_EN, a=gp('en', D9_MOM_EN))
d7 = SD['days']['7']['steps']
t7 = [x for x in d7 if x['type'] == 'truyen'][0]['scenes'][0]
if t7['en'] in (OLD7, D7_EN): stat['ngay7'] += setv(t7, en=D7_EN, a_en=gp('en', D7_EN))
else: sys.exit('ngày 7: khung 1 không như dự kiến')
for x in d7:
    if x['type'] == 'cham':
        for q in x['qs']:
            if q['say']['t'] in (OLD7, D7_EN): stat['ngay7'] += setv(q['say'], t=D7_EN, a=gp('en', D7_EN))
am = SD.get('aumap')
if am is not None:
    for k, v in {'en:' + D9_P3_EN: gp('en', D9_P3_EN), 'zh:' + D9_P3_ZH: gp('zh', D9_P3_ZH), 'en:' + D9_MOM_EN: gp('en', D9_MOM_EN),
                 'en:' + D7_EN: gp('en', D7_EN)}.items():
        if am.get(k) != v: am[k] = v
    body = json.dumps({k: v for k, v in SD.items() if k != 'aumap'}, ensure_ascii=False)
    for old in ('en:' + OLD9, 'zh:还有五分钟，Bông！十二点，我们吃蛋糕。', 'en:' + OLD7):        # bỏ khoá cũ nếu không còn chỗ nào dùng chữ này
        if old in am and json.dumps(old[3:], ensure_ascii=False)[1:-1] not in body: am.pop(old); stat['ngay9'] += 1
# ---- 5) gia đình Bông, gia đình Anna
DOI = [('en', 'She works at a hospital. My older sister is a student. I love my family!', 'She works at a hospital. My older brother is a student. I love my family!', None, None),
       ('zh', '这是我家的照片。我爸爸是司机。我妈妈是护士，她在医院工作。我姐姐是学生。', '这是我家的照片。我爸爸是司机。我妈妈是护士，她在医院工作。我哥哥是学生。', ('Wǒ jiějie shì', 'Wǒ gēge shì'), None),
       ('en', 'Her mom is a doctor. She works at the hospital. In the evening, they go to a restaurant.', 'Her dad is a doctor. He works at the hospital. In the evening, they go to a restaurant.', None, None),
       ('en', 'Her mom is a doctor. She works at the hospital.', 'Her dad is a doctor. He works at the hospital.', None, None),
       ('zh', '星期六，Anna去公园。她喜欢唱歌。然后她去医院。她妈妈是医生，在医院工作。', '星期六，Anna去公园。她喜欢唱歌。然后她去医院。她爸爸是医生，在医院工作。', ('Tā māma', 'Tā bàba'), None),
       ('zh', '她妈妈是医生，在医院工作。', '她爸爸是医生，在医院工作。', ('Tā māma', 'Tā bàba'), None),
       ('zh', '晚上，她们去饭店。厨师是Anna的叔叔！', '晚上，他们去饭店。厨师是Anna的叔叔！', None, 'zh_e2a9b39e84.mp3')]   # 她们/他们 đọc như nhau: giữ giọng cũ
def doi(o):
    for l, cu, moi, pyd, f in DOI:
        g = G + (f or fidl(l, moi) + '.mp3')
        for k, ak in ((l, 'a_' + l), ('t', 'a')):
            if o.get(k) == cu:
                has(g); o[k] = moi; stat['gia_dinh'] = stat.get('gia_dinh', 0) + 1
                if o.get(ak): o[ak] = g
                if pyd and o.get('py'): o['py'] = o['py'].replace(*pyd)
        if f'{l}:{cu}' in o: o.pop(f'{l}:{cu}'); o[f'{l}:{moi}'] = g
walk(SD, doi)
# ---- 6) tranh truyện, tranh từ, giọng còn thiếu
sys.path.insert(0, os.path.join(ROOT, 'cong-cu', 'tranh-truyen'))
import gan
gan.ap(SD, stat, G, fidl, has)
open(P, 'w', encoding='utf8').write(head + json.dumps(SD, ensure_ascii=False, separators=(',', ':')) + tail)
print('đã áp:', stat)
