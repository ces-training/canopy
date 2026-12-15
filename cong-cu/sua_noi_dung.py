"""Sửa nội dung web Canopy đã được chị Duyên duyệt ngày 15/12 (chạy trong build_canopy.py, sau khi dựng `days`).
Mọi chỗ sửa tiếng Trung đều có căn cứ ở claude/KeHoach_GiongTranh_Dot1_Canopy_1512.md (mục rà tiếng Trung).

1) Dọn ghi chú soạn bài lẫn vào chữ hiển thị (không đổi nội dung tiếng Trung): đáp án ô "tl", tiền tố "Truyện N: …—" của cảnh truyện, tiêu đề.
2) Ba câu gượng: 现在十月→现在是十月; 现在是星期一→今天是星期一 (ngày 8); 去工作→去上班 (ngày 59).
3) Khung truyện ngày 4 bị cụt giữa câu.
"""
import re

SUA_CAU = [   # (chuỗi cũ, chuỗi mới) — thay trong mọi chuỗi chữ của days / thầy Nam
    ('现在十月', '现在是十月'),
    ('你看日历，现在是星期一', '你看日历，今天是星期一'),
    ('我开车去工作', '我开车去上班'),
]
DIRTY_A = re.compile(r'\s/|/\s|[(（]|？\s*–')   # chỉ gạch ngang ngắn: dấu —— là lời thoại thật (ngày 44, 61)
PREFIX = re.compile(r'^Truyện \d+:[^—]*—\s*')
PREFIX2 = re.compile(r'^[^—。！？\s]{1,20}[（(][二三四五六七八九十]+[）)]\s*[—–]\s*')   # "Anna的生日（二）— …" (ngày 20, 28, 36)
TITLE_PREFIX = re.compile(r'^Truyện \d+:\s*')
TITLE_PY = re.compile(r'\s*[(（][^)）]*[A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ][^)）]*[)）]\s*$')   # chỉ ngoặc có pinyin; (二) là số phần, giữ


def clean_ans(a):
    a = a.strip()
    if '/' in a:
        a = a.split('/')[0].strip()
    else:
        i = a.find('？')
        j = a.find('。')
        if i >= 0 and 0 <= j < i:
            a = a[:j + 1]
    a = re.sub(r'\s*[(（].*$', '', a)
    return a.strip()


def ap_dung(days, nam_lines, py):
    stat = {'tl': 0, 'tien_to': 0, 'tieu_de': 0, 'cau': 0, 'khung_cut': 0}

    def walk(o):
        if isinstance(o, dict):
            for k, v in list(o.items()):
                if isinstance(v, str):
                    nv = v
                    for old, new in SUA_CAU:
                        if old in nv:
                            nv = nv.replace(old, new)
                    if nv != v:
                        o[k] = nv; stat['cau'] += 1
                        if k == 'zh' and o.get('py'):
                            o['py'] = py(nv, True)
                else:
                    walk(v)
        elif isinstance(o, list):
            for i, v in enumerate(o):
                if isinstance(v, str):
                    nv = v
                    for old, new in SUA_CAU:
                        nv = nv.replace(old, new)
                    if nv != v:
                        o[i] = nv; stat['cau'] += 1
                else:
                    walk(v)

    for n, d in days.items():
        for st in d['steps']:
            t = st.get('type')
            if t == 'tl':
                for it in st['items']:
                    if DIRTY_A.search(it.get('a', '')):
                        it['a'] = clean_ans(it['a']); it['apy'] = py(it['a'], True); stat['tl'] += 1
            if t == 'truyen':
                for key in ('scenes', 'scenes_en', 'scenes_zh'):
                    for sc in st.get(key, []):
                        if PREFIX.match(sc.get('zh', '')) or PREFIX2.match(sc.get('zh', '')):
                            sc['zh'] = PREFIX2.sub('', PREFIX.sub('', sc['zh'])); sc['py'] = py(sc['zh'], True); stat['tien_to'] += 1
                z = st.get('title_zh', '')
                if z and (TITLE_PREFIX.match(z) or TITLE_PY.search(z)):
                    st['title_zh'] = TITLE_PY.sub('', TITLE_PREFIX.sub('', z)); stat['tieu_de'] += 1
                if n == 4:
                    for sc in st.get('scenes', []):
                        if sc.get('zh') == '现在八点。Xiaomei和':
                            sc['en'] = "It's eight o'clock. Time for school!"
                            sc['zh'] = '现在八点。该去学校了！'; sc['py'] = py(sc['zh'], True); stat['khung_cut'] += 1
        walk(d)
    walk(nam_lines)
    return stat
