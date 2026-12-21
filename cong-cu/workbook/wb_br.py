# -*- coding: utf-8 -*-
"""Dữ liệu DUY NHẤT cho trang BRIDGE (英中桥, chuyển ngữ Anh ⇄ Trung) mỗi buổi 3–6 của Workbook Canopy Unit 1.
Đặt giữa các trang tiếng Anh và các trang chỉ có tiếng Trung. Chị Duyên duyệt 21/12/2026: 1 trang mỗi buổi,
đủ 3 mức (từ – cụm từ – câu), mỗi mức một bài NGHE (QR) và một bài ĐỌC, có cả hai chiều Anh→Trung và Trung→Anh.
Mức theo khung BRIDGE của web Canopy: 1 = từ tương đương · 2 = cụm từ · 3 = câu (nghe hiểu và đọc hiểu xuyên ngữ).
Từ đây sinh ra trang của con (wb_br_pages.py), băng nghe (wb_tracks.py), đáp án và lời nghe cho cô (wb_u1_co.py) và bản kiểm (python3 wb_br.py check).
Chỉ dùng chữ Trung thuộc YCT 1–2 hoặc đã học trên web ngày 1–12; giọng tiếng Anh chỉ lấy clip có sẵn; giọng Trung mới thu bằng giọng web.
Không gọi mạng, không dùng khoá."""
import os, re, sys, json, random
import wb_zh

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- pinyin của mọi chữ Trung in ra cho con (thêm vào wb_zh.PY)
PY = {
    # từ
    '星期一': 'xīngqīyī', '星期二': "xīngqī'èr", '星期三': 'xīngqīsān', '星期四': 'xīngqīsì', '星期五': 'xīngqīwǔ', '星期六': 'xīngqīliù', '星期天': 'xīngqītiān',
    '一月': 'yīyuè', '三月': 'sānyuè', '十月': 'shíyuè', '十二月': "shí'èryuè", '两点': 'liǎng diǎn', '一点钟': 'yì diǎn zhōng', '几点': 'jǐ diǎn',
    '分钟': 'fēnzhōng', '时间': 'shíjiān', '现在': 'xiànzài', '学校': 'xuéxiào', '星期几': 'xīngqī jǐ',
    # cụm từ
    '看日历': 'kàn rìlì', '去学校': 'qù xuéxiào', '星期六早上': 'xīngqīliù zǎoshang', '星期六晚上': 'xīngqīliù wǎnshang', '去沙滩': 'qù shātān',
    '游泳池边': 'yóuyǒngchí biān', '这个周末': 'zhège zhōumò', '找贝壳': 'zhǎo bèiké', '星期六和星期天': 'xīngqīliù hé xīngqītiān', '去游泳池': 'qù yóuyǒngchí',
    '十二个月': "shí'èr ge yuè", '我的生日': 'wǒ de shēngrì', '过生日': 'guò shēngrì', '这个月': 'zhège yuè', '一年': 'yì nián', '几月': 'jǐ yuè',
    '生日蛋糕': 'shēngrì dàngāo', '看钟': 'kàn zhōng', '吃蛋糕': 'chī dàngāo', '五分钟': 'wǔ fēnzhōng', '十分钟': 'shí fēnzhōng', '在学校': 'zài xuéxiào',
    '九点': 'jiǔ diǎn', '六点': 'liù diǎn',
    # câu
    '明天星期天。': 'Míngtiān xīngqītiān.', '今天星期一。': 'Jīntiān xīngqīyī.', '今天是星期天。': 'Jīntiān shì xīngqītiān.',
    '今天不是星期六，是星期天。': 'Jīntiān bú shì xīngqīliù, shì xīngqītiān.', '星期六和星期天是周末。': 'Xīngqīliù hé xīngqītiān shì zhōumò.',
    '星期天，我去游泳池。': 'Xīngqītiān, wǒ qù yóuyǒngchí.', '今天不是星期天，是星期六。': 'Jīntiān bú shì xīngqītiān, shì xīngqīliù.',
    '现在是六月。': 'Xiànzài shì liùyuè.', '一年有几个月？': 'Yì nián yǒu jǐ ge yuè?', '你的生日是六月吗？': 'Nǐ de shēngrì shì liùyuè ma?',
    '我喜欢十月，我的生日是六月。': 'Wǒ xǐhuan shíyuè, wǒ de shēngrì shì liùyuè.', '现在不是一点，是两点。': 'Xiànzài bú shì yì diǎn, shì liǎng diǎn.',
    '现在两点吗？': 'Xiànzài liǎng diǎn ma?',
    # đoạn ngắn cho bài ý chính (buổi 6)
    '十二点，我们吃蛋糕。': "Shí'èr diǎn, wǒmen chī dàngāo.", '今天星期六。我去沙滩。': 'Jīntiān xīngqīliù. Wǒ qù shātān.',
    '我六月过生日。我吃蛋糕。': 'Wǒ liùyuè guò shēngrì. Wǒ chī dàngāo.', '现在七点。我去学校。': 'Xiànzài qī diǎn. Wǒ qù xuéxiào.',
    '你看日历。今天星期几？': 'Nǐ kàn rìlì. Jīntiān xīngqī jǐ?', '今天星期天。我去游泳池。': 'Jīntiān xīngqītiān. Wǒ qù yóuyǒngchí.', '你喜欢蛋糕吗？': 'Nǐ xǐhuan dàngāo ma?', '今天星期六吗？': 'Jīntiān xīngqīliù ma?',
}
for _k, _v in PY.items(): wb_zh.PY.setdefault(_k, _v)

LV = {'w': ('Words', '词', 'cí'), 'p': ('Phrases', '词组', 'cízǔ'), 's': ('Sentences', '句子', 'jùzi'), 'g': ('Main idea', '大意', 'dàyì')}
PAUSE = {'w': 4.0, 'p': 5.0, 's': 6.5, 'g': 6.5}

# ---------------------------------------------------------------- dữ liệu bài
# k: lis (nghe, chọn thẻ A–H) · rd (đọc, chọn thẻ A–H) · same (đọc hai câu Anh – Trung: cùng nghĩa ✓ hay không ✗)
# dir: 'ez' = Anh → Trung (nghe/đọc tiếng Anh, chọn thẻ tiếng Trung) · 'ze' = Trung → Anh
# ex = (nguồn, đáp án) · items = [(nguồn, đáp án)] · extra = thẻ nhiễu thêm (cùng khung với các đáp án) · cols = số cột của khung thẻ
EX = {
    3: [
        dict(k='lis', lv='w', dir='ez', code='u1-b3-br1', ex=('Tuesday', '星期二'),
             items=[('Friday', '星期五'), ('Sunday', '星期天'), ('weekend', '周末'), ('pool', '游泳池'), ('beach', '沙滩')], extra=['星期六']),
        dict(k='rd', lv='w', dir='ze', ex=('星期四', 'Thursday'),
             items=[('星期一', 'Monday'), ('星期三', 'Wednesday'), ('星期六', 'Saturday'), ('星期', 'week'), ('今天', 'today')], extra=['calendar']),
        dict(k='lis', lv='p', dir='ze', code='u1-b3-br2', ex=('星期几', 'what day'),
             items=[('星期六早上', 'on Saturday morning'), ('星期六晚上', 'on Saturday evening'), ('看日历', 'look at the calendar'), ('去学校', 'go to school'),
                    ('去沙滩', 'go to the beach')], extra=['by the pool', 'on Sunday']),
        dict(k='rd', lv='p', dir='ez', ex=('on Sunday', '星期天'),
             items=[('by the pool', '游泳池边'), ('this weekend', '这个周末'), ('find shells', '找贝壳'), ('Saturday and Sunday', '星期六和星期天'),
                    ('go to the pool', '去游泳池')], extra=['去学校', '星期六早上']),
        dict(k='lis', lv='s', dir='ez', code='u1-b3-br3', ex=('What day is it today?', '今天星期几？'),
             items=[("It's Saturday.", '今天星期六。'), ("It's not Sunday today.", '今天不是星期天。'), ('Look at the calendar.', '你看日历。'),
                    ('Tomorrow is Sunday.', '明天星期天。'), ("It's Friday today.", '今天星期五。')], extra=['今天星期天。', '今天星期一。']),
        dict(k='same', lv='s', ex=("It's Monday today.", '今天星期一。', True),
             items=[('On Sunday, I play by the pool.', '星期天，我在游泳池边玩。', True), ("Today isn't Sunday. It's Saturday.", '今天不是星期六，是星期天。', False),
                    ('Saturday and Sunday are the weekend.', '星期六和星期天是周末。', True), ('Is it Saturday today?', '今天星期六吗？', True),
                    ('I go to the pool on Saturday.', '星期天，我去游泳池。', False)]),
    ],
    4: [
        dict(k='lis', lv='w', dir='ez', code='u1-b4-br1', ex=('January', '一月'),
             items=[('March', '三月'), ('June', '六月'), ('October', '十月'), ('December', '十二月'), ('year', '年')], extra=['日历']),
        dict(k='rd', lv='w', dir='ze', ex=('月', 'month'),
             items=[('一月', 'January'), ('三月', 'March'), ('六月', 'June'), ('十月', 'October'), ('年', 'year')], extra=['birthday']),
        dict(k='lis', lv='p', dir='ze', code='u1-b4-br2', ex=('六月', 'in June'),
             items=[('看日历', 'look at the calendar'), ('过生日', 'have a birthday'), ('这个月', 'this month'), ('我的生日', 'my birthday'), ('一年', 'a year')],
             extra=['twelve months', 'what month']),
        dict(k='rd', lv='p', dir='ez', ex=('what month', '几月'),
             items=[('twelve months', '十二个月'), ('in October', '十月'), ('in December', '十二月'), ('a birthday cake', '生日蛋糕'), ('in March', '三月')],
             extra=['六月', '一年']),
        dict(k='lis', lv='s', dir='ze', code='u1-b4-br3', ex=('现在是几月？', 'What month is it?'),
             items=[('现在是十月。', "It's October."), ('我的生日是六月。', 'My birthday is in June.'), ('一年有十二个月。', 'A year has twelve months.'),
                    ('你看日历。', 'Look at the calendar.'), ('现在是一月。', "It's January.")], extra=["It's December.", 'My birthday is in March.']),
        dict(k='same', lv='s', ex=("It's June now.", '现在是六月。', True),
             items=[('My birthday is in March.', '我的生日是六月。', False), ('How many months are in a year?', '一年有几个月？', True),
                    ("It's October now.", '现在是十二月。', False), ('Is your birthday in June?', '你的生日是六月吗？', True),
                    ('I like June. My birthday is in October.', '我喜欢十月，我的生日是六月。', False)]),
    ],
    5: [
        dict(k='lis', lv='w', dir='ez', code='u1-b5-br1', ex=("seven o'clock", '七点'),
             items=[("twelve o'clock", '十二点'), ("one o'clock", '一点钟'), ('what time', '几点'), ('clock', '钟'), ('cake', '蛋糕')], extra=['两点']),
        dict(k='rd', lv='w', dir='ze', ex=('钟', 'clock'),
             items=[('时间', 'time'), ('现在', 'now'), ('学校', 'school'), ('生日', 'birthday'), ('日历', 'calendar')], extra=['week']),
        dict(k='lis', lv='p', dir='ze', code='u1-b5-br2', ex=('看钟', 'look at the clock'),
             items=[('吃蛋糕', 'eat cake'), ('五分钟', 'five minutes'), ('去学校', 'go to school'), ('八点', "eight o'clock"), ('看日历', 'look at the calendar')],
             extra=['at school', 'a birthday cake']),
        dict(k='rd', lv='p', dir='ez', ex=('what time', '几点'),
             items=[('a birthday cake', '生日蛋糕'), ('ten minutes', '十分钟'), ('at school', '在学校'), ("nine o'clock", '九点'), ("six o'clock", '六点')],
             extra=['去学校', '八点']),
        dict(k='lis', lv='s', dir='ez', code='u1-b5-br3', cols=3, ex=('What time is it?', '现在几点？'),
             items=[("It's seven o'clock.", '现在七点。'), ("It's two o'clock now.", '现在两点。'), ("It's not two o'clock. It's one o'clock.", '现在不是两点，是一点。'),
                    ('At twelve o\'clock, we have some cake.', '十二点，我们吃蛋糕。'), ("It's Friday today.", '今天星期五。')],
             extra=['现在十二点。', '现在一点钟。', '今天星期一。']),
        dict(k='same', lv='s', ex=("It's twelve o'clock.", '现在十二点。', True),
             items=[("It's not one o'clock. It's two o'clock.", '现在不是两点，是一点。', False), ('Do you like cake?', '你喜欢蛋糕吗？', True),
                    ("I go to school at eight o'clock.", '我八点去学校。', True), ("It's seven o'clock.", '现在两点。', False),
                    ("Is it one o'clock now?", '现在两点吗？', False)]),
    ],
    6: [
        dict(k='lis', lv='w', dir='ez', code='u1-b6-br1', ex=('Sunday', '星期天'),
             items=[('weekend', '周末'), ('October', '十月'), ('calendar', '日历'), ("seven o'clock", '七点'), ('clock', '钟')], extra=['十二点']),
        dict(k='lis', lv='p', dir='ze', code='u1-b6-br2', ex=('看日历', 'look at the calendar'),
             items=[('去学校', 'go to school'), ('星期六早上', 'on Saturday morning'), ('十二个月', 'twelve months'), ('吃蛋糕', 'eat cake'), ('五分钟', 'five minutes')],
             extra=['what time', 'on Sunday']),
        dict(k='rd', lv='p', dir='ez', ex=('what time', '几点'),
             items=[('what month', '几月'), ('what day', '星期几'), ('a year', '一年'), ('my birthday', '我的生日'), ('by the pool', '游泳池边')], extra=['看钟', '这个周末']),
        dict(k='lis', lv='s', dir='ze', code='u1-b6-br3', ex=('今天星期几？', 'What day is it today?'),
             items=[('现在几点？', 'What time is it?'), ('现在是几月？', 'What month is it?'), ('我的生日是六月。', 'My birthday is in June.'),
                    ('星期天，我在游泳池边玩。', 'On Sunday, I play by the pool.'), ('现在不是两点，是一点。', "It's not two o'clock. It's one o'clock.")],
             extra=["It's Saturday.", 'Look at the calendar.']),
        dict(k='same', lv='s', ex=('A year has twelve months.', '一年有十二个月。', True),
             items=[("At twelve o'clock, we have some cake.", '十二点，我们吃蛋糕。', True), ("It's one o'clock, not two o'clock.", '现在不是一点，是两点。', False),
                    ('On Sunday, I go to school.', '星期天，我去游泳池。', False), ('My birthday is in March.', '我的生日是三月。', True),
                    ("It's not Sunday today. It's Saturday.", '今天不是星期天，是星期六。', True)]),
        dict(k='rd', lv='g', dir='ze', ex=('十二点，我们吃蛋糕。', 'Cake time'),
             items=[('今天星期六。我去沙滩。', 'A day at the beach'), ('我六月过生日。我吃蛋糕。', 'My birthday'), ('现在七点。我去学校。', 'Time for school'),
                    ('你看日历。今天星期几？', 'What day is it?'), ('今天星期天。我去游泳池。', 'Fun at the pool')], extra=['Twelve months', 'Monday morning']),
    ],
}

THEME = {3: ('星期', 'xīngqī', 'Days of the week'), 4: ('月', 'yuè', 'Months of the year'), 5: ('点', 'diǎn', 'What time is it?'), 6: ('复习', 'fùxí', 'Review')}

# ---------------------------------------------------------------- bài ý chính (BRIDGE 4), chỉ buổi 6 — thêm sau khi đo chỗ trống của trang (xem GIST)
GIST = {}

def is_zh(s): return bool(re.search(r'[\u4e00-\u9fff]', s))

def exercises(sess):
    return [(i + 1, e) for i, e in enumerate(EX[sess])]

def bank_of(sess, i):
    """Thứ tự thẻ trong khung của bài i (0-based): xáo cố định theo buổi và số bài; câu mẫu không đứng ở A."""
    e = EX[sess][i]
    if e['k'] == 'same': return []
    cards = [e['ex'][1]] + [a for _, a in e['items']] + list(e.get('extra', []))
    for tries in range(200):
        r = random.Random(sess * 100 + i * 7 + tries)
        b = list(cards); r.shuffle(b)
        letters = [b.index(a) for _, a in e['items']]
        if b.index(e['ex'][1]) != 0 and all(letters[j] != letters[j + 1] for j in range(len(letters) - 1)) \
           and all(abs(letters[j] - letters[j + 1]) > 0 for j in range(len(letters) - 1)):
            return b
    return cards

LET = 'ABCDEFGHI'

def answers(sess):
    """[(số bài, tên dạng, [đáp án từng câu])] cho bản của cô; câu mẫu không tính."""
    out = []
    for n, e in exercises(sess):
        if e['k'] == 'same':
            a = ['✓ cùng nghĩa' if ok else '✗ khác nghĩa' for _, _, ok in e['items']]
        else:
            b = bank_of(sess, n - 1)
            a = [f"{LET[b.index(ans)]} ({ans})" for _, ans in e['items']]
        out.append((n, e['k'], a))
    return out

def n_items(sess):
    return sum(len(e['items']) for _, e in exercises(sess))

NAMES = {'lis': 'Nghe · nghe một ngôn ngữ, chọn thẻ cùng nghĩa ở ngôn ngữ kia (A–H)', 'rd': 'Đọc · đọc một ngôn ngữ, chọn thẻ cùng nghĩa ở ngôn ngữ kia (A–H)',
         'same': 'Đọc · hai câu Anh – Trung, cùng nghĩa ✓ hay khác nghĩa ✗'}
DIRNAME = {'ez': 'Anh → Trung', 'ze': 'Trung → Anh'}
LVNAME = {'w': 'Mức 1 · Từ', 'p': 'Mức 2 · Cụm từ', 's': 'Mức 3 · Câu'}

# ---------------------------------------------------------------- băng nghe
def audio_specs():
    """{mã: dict(lang, title, ex, items, pause)}; mỗi dòng phát bằng đúng một ngôn ngữ (không trộn Anh–Trung trong một dòng)."""
    out = {}
    for sess in EX:
        for n, e in exercises(sess):
            if e['k'] != 'lis': continue
            lang = 'en' if e['dir'] == 'ez' else 'zh'
            lv = LV[e['lv']][0]
            tit = f"Session {sess} · Bridge · {lv} · " + ('Listen to English' if lang == 'en' else 'Listen to Chinese')
            out[e['code']] = dict(lang=lang, title=tit, ex=[e['ex'][0]], items=[[s] for s, _ in e['items']], pause=PAUSE[e['lv']], sess=sess, lv=e['lv'])
    return out

def zh_lines():
    """Mọi câu Trung cần có giọng cho các băng Bridge."""
    ls = set()
    for code, sp in audio_specs().items():
        if sp['lang'] == 'zh': ls |= set(sp['ex']) | {x for it in sp['items'] for x in it}
    return sorted(ls)

def en_lines():
    ls = set()
    for code, sp in audio_specs().items():
        if sp['lang'] == 'en': ls |= set(sp['ex']) | {x for it in sp['items'] for x in it}
    return sorted(ls)

# ---------------------------------------------------------------- kiểm tra
VI = re.compile('[ăâđêôơưĂÂĐÊÔƠƯàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]')

def strings():
    acc = []
    for sess in EX:
        for n, e in exercises(sess):
            if e['k'] == 'same':
                for en, zh, ok in [e['ex']] + e['items']: acc += [en, zh]
            else:
                for s, a in [e['ex']] + e['items']: acc += [s, a]
                acc += list(e.get('extra', []))
    return acc

def check():
    bad = 0
    ok = wb_zh.allowed_chars()
    c = json.load(open(os.path.join(HERE, 'out', 'clips.json'), encoding='utf-8'))
    extra = {}
    ep = os.path.join(HERE, 'audio_zh', 'extra_clips.json')
    if os.path.exists(ep): extra = json.load(open(ep, encoding='utf-8'))
    # 1. chữ Trung, pinyin, tiếng Việt
    for s in sorted(set(strings())):
        if VI.search(s): print('CÓ CHỮ VIỆT:', s); bad += 1
        if is_zh(s):
            miss = {ch for ch in s if '\u4e00' <= ch <= '\u9fff' and ch not in ok}
            if miss: print('CHỮ NGOÀI DANH SÁCH:', s, ''.join(sorted(miss))); bad += 1
            if s not in wb_zh.PY: print('THIẾU PINYIN:', s); bad += 1
            else:
                m = wb_zh.check_py(s, wb_zh.PY[s])
                if m: print('PINYIN LỆCH:', s, '|', m); bad += 1
    # 2. khung thẻ, số câu, đáp án
    for sess in EX:
        for n, e in exercises(sess):
            tag = f'buổi {sess} bài {n}'
            if len(e['items']) < 5: print('ÍT HƠN 5 CÂU:', tag); bad += 1
            if e['k'] == 'same':
                oks = [x[2] for x in e['items']]
                if all(oks) or not any(oks): print('TOÀN ✓ HOẶC TOÀN ✗:', tag); bad += 1
                continue
            cards = [e['ex'][1]] + [a for _, a in e['items']] + list(e.get('extra', []))
            if len(set(cards)) != len(cards): print('THẺ TRÙNG:', tag, cards); bad += 1
            if len(cards) > 9: print('QUÁ 9 THẺ:', tag); bad += 1
            srcs = [e['ex'][0]] + [s for s, _ in e['items']]
            if len(set(srcs)) != len(srcs): print('CÂU NGUỒN TRÙNG:', tag, srcs); bad += 1
            want_zh = e['dir'] == 'ez'                        # thẻ là tiếng Trung khi chiều Anh → Trung
            for t in cards:
                if is_zh(t) != want_zh: print('SAI NGÔN NGỮ THẺ:', tag, t); bad += 1
            for t in srcs:
                if is_zh(t) == want_zh: print('SAI NGÔN NGỮ CÂU NGUỒN:', tag, t); bad += 1
    # 3. giọng đọc
    miss_zh = []
    for code, sp in audio_specs().items():
        for t in sp['ex'] + [x for it in sp['items'] for x in it]:
            if sp['lang'] == 'en' and t not in c['en']: print('THIẾU CLIP ANH:', t); bad += 1
            if sp['lang'] == 'zh' and t not in c['zh'] and t not in extra: miss_zh.append(t)
    if miss_zh: print('CHƯA CÓ GIỌNG TRUNG (cần thu):', sorted(set(miss_zh)))
    print('kiểm xong:', 'có', bad, 'lỗi' if bad else 'không lỗi', '· câu Trung cần thu:', len(set(miss_zh)))
    return bad

def check_words():
    W = wb_zh.cedict_words()
    ws = sorted({s for s in strings() if is_zh(s) and len(s) <= 5})
    for w in ws:
        v = W.get(w)
        print(f'  {w}: {v[0] if v else "—(không có nguyên cụm; kiểm từng chữ)"}  {(v[1][:48] if v else "")}')

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'check': sys.exit(1 if check() else 0)
    elif cmd == 'words': check_words()
    elif cmd == 'lines':
        print('ZH:', zh_lines()); print('EN:', en_lines())
    elif cmd == 'count':
        for s in EX: print(s, n_items(s), 'câu ·', len(EX[s]), 'bài')
    else: print(__doc__)
