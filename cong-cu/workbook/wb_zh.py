# -*- coding: utf-8 -*-
"""Dữ liệu DUY NHẤT cho 2 trang tiếng Trung mỗi buổi (buổi 3–6) của Workbook Canopy Unit 1.
Từ đây sinh ra: trang của con (wb_zh_pages.py), băng nghe (wb_tracks.py), đáp án và lời nghe cho cô (wb_u1_co.py),
danh sách câu cần thu giọng (python3 wb_zh.py lines) và bản kiểm chữ – pinyin (python3 wb_zh.py check).
Khuôn bài theo đề YCT 2 (nghe 4 phần, đọc 4 phần) và YCT 口试 sơ cấp (nghe lặp lại, nghe trả lời, xem tranh nói).
Mỗi buổi: trang A = 听说 (nghe, nói), trang B = 读写 (đọc, viết). Luân phiên 4 buổi: mỗi phần của YCT 2 xuất hiện 2 lần.
Không gọi mạng, không dùng khoá."""
import os, re, sys, json, gzip

HERE = os.path.dirname(os.path.abspath(__file__))
TU = lambda n: f'tai-nguyen/cp/tu/{n}.webp'
TG = lambda n: f'tai-nguyen/tranh/{n}.webp'
SUN = 'tai-nguyen/tranh/sunday.webp'
SC = lambda n: f'tai-nguyen/canh/u1/{n}.webp'
DAYPIC = {'Monday': TU('monday'), 'Tuesday': TU('tuesday'), 'Wednesday': TU('wednesday'), 'Thursday': TU('thursday'),
          'Friday': TU('friday'), 'Saturday': TU('saturday'), 'Sunday': SUN}
ZHD = {'Monday': ('星期一', 'xīngqīyī'), 'Tuesday': ('星期二', "xīngqī'èr"), 'Wednesday': ('星期三', 'xīngqīsān'),
       'Thursday': ('星期四', 'xīngqīsì'), 'Friday': ('星期五', 'xīngqīwǔ'), 'Saturday': ('星期六', 'xīngqīliù'),
       'Sunday': ('星期天', 'xīngqītiān')}
D = DAYPIC
LET = 'ABCDEF'

# ---------------------------------------------------------------- pinyin của mọi câu in ra cho con
# Quy ước theo web Canopy: tháng viết liền (liùyuè), "yì nián", "ge" nhẹ, "nǎr". Mọi dòng được máy so với pypinyin (python3 wb_zh.py check).
PY = {
    # từ và cụm
    '游泳池': 'yóuyǒngchí', '沙滩': 'shātān', '贝壳': 'bèiké', '周末': 'zhōumò', '日历': 'rìlì', '钟': 'zhōng',
    '七点': 'qī diǎn', '十二点': "shí'èr diǎn", '生日': 'shēngrì', '蛋糕': 'dàngāo',
    '几': 'jǐ', '是': 'shì', '月': 'yuè', '年': 'nián', '的': 'de', '不': 'bù', '吗': 'ma', '呢': 'ne', '和': 'hé', '很': 'hěn',
    # câu hỏi
    '今天星期几？': 'Jīntiān xīngqī jǐ?', '你星期天去哪儿？': 'Nǐ xīngqītiān qù nǎr?', '你看什么？': 'Nǐ kàn shénme?',
    '今天星期六吗？': 'Jīntiān xīngqīliù ma?', '你喜欢星期几？': 'Nǐ xǐhuan xīngqī jǐ?', '星期一你去学校吗？': 'Xīngqīyī nǐ qù xuéxiào ma?',
    '现在是几月？': 'Xiànzài shì jǐ yuè?', '你的生日是几月？': 'Nǐ de shēngrì shì jǐ yuè?', '一年有几个月？': 'Yì nián yǒu jǐ ge yuè?',
    '现在几点？': 'Xiànzài jǐ diǎn?', '今天星期一吗？': 'Jīntiān xīngqīyī ma?', '你们几点吃蛋糕？': 'Nǐmen jǐ diǎn chī dàngāo?',
    '你喜欢蛋糕吗？': 'Nǐ xǐhuan dàngāo ma?', '现在两点吗？': 'Xiànzài liǎng diǎn ma?', '你去哪儿？': 'Nǐ qù nǎr?',
    '你几点去学校？': 'Nǐ jǐ diǎn qù xuéxiào?', '星期天，你去哪儿？': 'Xīngqītiān, nǐ qù nǎr?', '星期六，你去哪儿？': 'Xīngqīliù, nǐ qù nǎr?',
    "十二点，你吃什么？": "Shí'èr diǎn, nǐ chī shénme?",
    # câu trả lời
    '今天星期一。': 'Jīntiān xīngqīyī.', '今天星期二。': "Jīntiān xīngqī'èr.", '今天星期三。': 'Jīntiān xīngqīsān.', '今天星期五。': 'Jīntiān xīngqīwǔ.',
    '今天星期六。': 'Jīntiān xīngqīliù.', '今天星期天。': 'Jīntiān xīngqītiān.', '今天不是星期天。': 'Jīntiān bú shì xīngqītiān.',
    '我去游泳池。': 'Wǒ qù yóuyǒngchí.', '我看日历。': 'Wǒ kàn rìlì.', '对！': 'Duì!', '去，我去学校。': 'Qù, wǒ qù xuéxiào.',
    '我喜欢星期六。': 'Wǒ xǐhuan xīngqīliù.', '我喜欢蛋糕。': 'Wǒ xǐhuan dàngāo.', '我去学校。': 'Wǒ qù xuéxiào.',
    '现在七点。': 'Xiànzài qī diǎn.', '现在两点。': 'Xiànzài liǎng diǎn.', '现在十二点。': "Xiànzài shí'èr diǎn.", '现在一点钟。': 'Xiànzài yì diǎn zhōng.',
    '十二点。': "Shí'èr diǎn.", '现在不是两点，是一点。': 'Xiànzài bú shì liǎng diǎn, shì yì diǎn.',
    '现在是一月。': 'Xiànzài shì yīyuè.', '现在是三月。': 'Xiànzài shì sānyuè.', '现在是六月。': 'Xiànzài shì liùyuè.', '现在是十月。': 'Xiànzài shì shíyuè.',
    "现在是十二月。": "Xiànzài shì shí'èryuè.", '我的生日是三月。': 'Wǒ de shēngrì shì sānyuè.', '我的生日是六月。': 'Wǒ de shēngrì shì liùyuè.',
    '我的生日是十月。': 'Wǒ de shēngrì shì shíyuè.', "我的生日是十二月。": "Wǒ de shēngrì shì shí'èryuè.",
    '一年有十二个月。': "Yì nián yǒu shí'èr ge yuè.", '我八点去学校。': 'Wǒ bā diǎn qù xuéxiào.', '我看钟。': 'Wǒ kàn zhōng.',
    '不是，今天星期天。': 'Bú shì, jīntiān xīngqītiān.', '我吃蛋糕。': 'Wǒ chī dàngāo.', '我去沙滩。': 'Wǒ qù shātān.',
    '星期天，我在游泳池边玩。': 'Xīngqītiān, wǒ zài yóuyǒngchí biān wán.', '你看日历。': 'Nǐ kàn rìlì.', '你看钟。': 'Nǐ kàn zhōng.',
    '十二点，我们吃蛋糕。': "Shí'èr diǎn, wǒmen chī dàngāo.", '现在是几月？': 'Xiànzài shì jǐ yuè?',
    # câu điền từ ({} = ô trống)
    '现在{}十月。': "Xiànzài {} shíyuè.", '现在是{}月？': 'Xiànzài shì {} yuè?', '一年有十二个{}。': "Yì nián yǒu shí'èr ge {}.",
    '我{}生日是六月。': 'Wǒ {} shēngrì shì liùyuè.', '我{}去学校，今天是星期天。': 'Wǒ {} qù xuéxiào, jīntiān shì xīngqītiān.',
    '一{}有十二个月。': "Yì {} yǒu shí'èr ge yuè.", '今天是星期六，我{}高兴。': 'Jīntiān shì xīngqīliù, wǒ {} gāoxìng.',
    '今天星期一{}？': 'Jīntiān xīngqīyī {}?', '现在{}点？': 'Xiànzài {} diǎn?', '我的生日是六月，你的{}？': 'Wǒ de shēngrì shì liùyuè, nǐ de {}?',
    '星期六{}星期天是周末。': 'Xīngqīliù {} xīngqītiān shì zhōumò.', '今天{}是星期天，是星期六。': 'Jīntiān {} shì xīngqītiān, shì xīngqīliù.',
    # bài sắp xếp (đáp án)
    '今天星期几？': 'Jīntiān xīngqī jǐ?', '一年有十二个月。': "Yì nián yǒu shí'èr ge yuè.", '我八点去学校。': 'Wǒ bā diǎn qù xuéxiào.',
    # từ gợi ý cho 看图说话
    '星期一': 'xīngqīyī', '星期天': 'xīngqītiān', '六月': 'liùyuè', '十二点': "shí'èr diǎn", '玩': 'wán', '今天': 'jīntiān', '星期': 'xīngqī',
    '日历': 'rìlì', '生日': 'shēngrì', '蛋糕': 'dàngāo',
    # thẻ chữ để sắp xếp
    '去': 'qù', '八点': 'bā diǎn', '学校': 'xuéxiào', '我': 'wǒ', '一年': 'yì nián', '个月': 'ge yuè', '有': 'yǒu', '十二': "shí'èr",
}

# ---------------------------------------------------------------- dữ liệu bài
# Kiểu bài (k): l_tick, l_pic6, l_pic3, l_txt3 (nghe: 4 phần YCT 2) · r_tick, r_pic6, r_match, r_cloze (đọc: 4 phần YCT 2)
#              rep, ans, desc, partner (nói, 口试) · trace, write, order (viết)
# idx = chỉ số đáp án đúng (0 = A). ex = câu mẫu (không tính điểm).
EX = {
    3: {
        'theme': ('星期', 'xīngqī', 'Days of the week'),
        'A': [
            dict(k='l_tick', code='u1-b3-l1', ex=(D['Wednesday'], '星期三', True),
                 items=[(D['Friday'], '星期五', True), (D['Monday'], '星期六', False), (D['Saturday'], '星期天', False),
                        (D['Tuesday'], '星期二', True), (D['Thursday'], '星期一', False)]),
            dict(k='l_pic6', code='u1-b3-l2', pics=[D['Monday'], D['Wednesday'], D['Friday'], D['Saturday'], D['Sunday'], D['Tuesday']],
                 ex=('今天星期三。', 1),
                 items=[('今天星期五。', 2), ('今天星期一。', 0), ('今天星期天。', 4), ('今天星期二。', 5), ('今天星期六。', 3)]),
            dict(k='rep', code='u1-b3-rep',
                 items=['今天星期六。', '星期天，我在游泳池边玩。', '你看日历。', '今天不是星期天。', '今天星期几？']),
            dict(k='ans', code='u1-b3-ans',
                 items=[(TU('what_day'), '今天星期几？', '今天星期＿＿。 (theo hôm nay)'),
                        (TU('weekend'), '星期天，你去哪儿？', '我去＿＿。 (nơi con thích, ví dụ 我去游泳池。)'),
                        (TU('week'), '你喜欢星期几？', '我喜欢星期＿＿。 (của con)'),
                        (TU('calendar'), '你看什么？', '我看日历。')]),
            dict(k='partner', pairs=[('今天星期几？', 'Jīntiān xīngqī jǐ?'), ('今天星期＿＿。', 'Jīntiān xīngqī …')],
                 survey=dict(q='你喜欢星期几？', pre='我喜欢星期', post='。', py='Wǒ xǐhuan xīngqī …', n=3)),
        ],
        'B': [
            dict(k='trace', chars=[('星', 'xīng'), ('期', 'qī'), ('天', 'tiān')], who='xiaomei'),
            dict(k='write', guide='二三四五六', sub='Xiě yi xiě. · Write 二 三 四 五 六 in the box.', picw=9,
                 items=[(D['Tuesday'], '今天星期', '。', 'Jīntiān xīngqī…', '二'), (D['Thursday'], '今天星期', '。', 'Jīntiān xīngqī…', '四'),
                        (D['Friday'], '今天星期', '。', 'Jīntiān xīngqī…', '五'), (D['Saturday'], '今天星期', '。', 'Jīntiān xīngqī…', '六')]),
            dict(k='r_tick', ex=(TU('pool'), '游泳池', True),
                 items=[(TU('shell'), '沙滩', False), (TU('weekend'), '周末', True), (TU('pool'), '贝壳', False),
                        (TU('beach'), '沙滩', True), (TU('calendar'), '周末', False)]),
            dict(k='r_match', answers=['我去游泳池。', '今天星期六。', '对！', '我看日历。', '去，我去学校。', '我喜欢星期六。'],
                 ex=('今天星期几？', 1),
                 items=[('你星期天去哪儿？', 0), ('你看什么？', 3), ('今天星期六吗？', 2), ('你喜欢星期几？', 5), ('星期一你去学校吗？', 4)]),
        ],
    },
    4: {
        'theme': ('月', 'yuè', 'Months of the year'),
        'A': [
            dict(k='l_pic3', code='u1-b4-l3', w=18,
                 ex=(['现在是几月？', '现在是十月。'], [TU('january'), TU('october'), TU('march')], 1),
                 items=[(['你的生日是几月？', '我的生日是六月。'], [TU('december'), TU('march'), TU('june')], 2),
                        (['现在是几月？', '现在是十二月。'], [TU('december'), TU('june'), TU('october')], 0),
                        (['你看什么？', '我看日历。'], [TU('clock'), TU('tv'), TU('calendar')], 2),
                        (['现在是几月？', '现在是一月。'], [TU('march'), TU('january'), TU('december')], 1),
                        (['你的生日是几月？', '我的生日是三月。'], [TU('march'), TU('october'), TU('june')], 0)]),
            dict(k='l_txt3', code='u1-b4-l4',
                 ex=('现在几点？', ['现在七点。', '今天星期五。', '我的生日是六月。'], 0),
                 items=[('现在是几月？', ['现在两点。', '现在是十月。', '今天星期六。'], 1),
                        ('你的生日是几月？', ['今天星期一。', '十二点。', '我的生日是六月。'], 2),
                        ('一年有几个月？', ['一年有十二个月。', '现在是一月。', '今天星期天。'], 0),
                        ('你看什么？', ['现在七点。', '一年有十二个月。', '我看日历。'], 2),
                        ('今天星期一吗？', ['十二点。', '对！', '现在是三月。'], 1)]),
            dict(k='ans', code='u1-b4-ans',
                 items=[(TG('birthday'), '你的生日是几月？', '我的生日是＿＿月。 (câu trả lời của con)'),
                        (TU('month'), '现在是几月？', '现在是＿＿月。 (theo tháng hiện tại)'),
                        (TU('year'), '一年有几个月？', '一年有十二个月。'),
                        (TU('week'), '今天星期几？', '今天星期＿＿。 (theo hôm nay)')]),
            dict(k='partner', pairs=[('现在是几月？', 'Xiànzài shì jǐ yuè?'), ('我的生日是＿＿月。', 'Wǒ de shēngrì shì … yuè.')]),
        ],
        'B': [
            dict(k='trace', chars=[('月', 'yuè'), ('年', 'nián'), ('日', 'rì')], who='anna'),
            dict(k='write', guide='一三六十', sub='Xiě yi xiě. · Write 一 三 六 十 in the box.', picw=9,
                 items=[(TU('january'), '现在是', '月。', 'Xiànzài shì … yuè.', '一'), (TU('march'), '现在是', '月。', 'Xiànzài shì … yuè.', '三'),
                        (TU('june'), '现在是', '月。', 'Xiànzài shì … yuè.', '六'), (TU('october'), '现在是', '月。', 'Xiànzài shì … yuè.', '十')]),
            dict(k='r_pic6', pics=[TU('january'), TU('march'), TU('june'), TU('october'), TU('december'), TU('calendar')],
                 ex=(('你的生日是几月？', '我的生日是十月。'), 3),
                 items=[(('现在是几月？', '现在是六月。'), 2), (('你看什么？', '我看日历。'), 5), (('你的生日是几月？', '我的生日是十二月。'), 4),
                        (('现在是几月？', '现在是一月。'), 0), (('你的生日是几月？', '我的生日是三月。'), 1)]),
            dict(k='r_cloze', bank=['几', '是', '月', '年', '的', '不'],
                 ex=('现在{}十月。', 1),
                 items=[('现在是{}月？', 0), ('一年有十二个{}。', 2), ('我{}生日是六月。', 4), ('一{}有十二个月。', 3), ('今天{}是星期天，是星期六。', 5)]),
        ],
    },
    5: {
        'theme': ('点', 'diǎn', "What time is it?"),
        'A': [
            dict(k='l_tick', code='u1-b5-yct', ex=(TU('seven_o_clock'), '七点', True),
                 items=[(TU('twelve_o_clock'), '十二点', True), (TU('two_o_clock'), '一点钟', False), (TU('seven_o_clock'), '两点', False),
                        (TU('one_o_clock'), '一点钟', True), (D['Tuesday'], '星期三', False)]),
            dict(k='l_pic6', code='u1-b5-l2',
                 pics=[TU('two_o_clock'), TG('cake'), TU('seven_o_clock'), TU('pool'), TU('one_o_clock'), TU('look_at_the_calendar')],
                 ex=('现在七点。', 2),
                 items=[('现在两点。', 0), ('现在一点钟。', 4), ('十二点，我们吃蛋糕。', 1), ('你看日历。', 5), ('星期天，我在游泳池边玩。', 3)]),
            dict(k='rep', code='u1-b5-rep',
                 items=['现在几点？', '现在七点。', '十二点，我们吃蛋糕。', '现在不是两点，是一点。', '你看钟。']),
            dict(k='ans', code='u1-b5-ans',
                 items=[(TU('what_time'), '现在几点？', '现在＿＿点。 (theo giờ thật)'),
                        (TU('clock'), '你看什么？', '我看钟。'),
                        (TU('what_day'), '今天星期几？', '今天星期＿＿。 (theo hôm nay)'),
                        (TU('pool'), '星期天，你去哪儿？', '我去游泳池。 (hoặc nơi con thích)')]),
            dict(k='partner', pairs=[('现在几点？', 'Xiànzài jǐ diǎn?'), ('现在＿＿点。', 'Xiànzài … diǎn.')],
                 survey=dict(q='你几点去学校？', pre='我', post='点去学校。', py='Wǒ … diǎn qù xuéxiào.', n=3)),
        ],
        'B': [
            dict(k='trace', chars=[('点', 'diǎn'), ('钟', 'zhōng')], who='leo'),
            dict(k='write', guide='七十二一', sub='Xiě yi xiě. · Write 七 十二 一 in the box.', picw=10,
                 items=[(TU('seven_o_clock'), '现在', '点。', 'Xiànzài … diǎn.', '七'), (TU('twelve_o_clock'), '现在', '点。', 'Xiànzài … diǎn.', '十二'),
                        (TU('one_o_clock'), '现在', '点。', 'Xiànzài … diǎn.', '一')]),
            dict(k='r_tick', ex=(TU('clock'), '钟', True),
                 items=[(TG('cake'), '日历', False), (TU('seven_o_clock'), '七点', True), (TG('birthday'), '生日', True),
                        (TU('calendar'), '钟', False), (TU('two_o_clock'), '十二点', False)]),
            dict(k='r_match', answers=['我去学校。', '现在不是两点，是一点。', '十二点。', '现在七点。', '今天星期一。', '我喜欢蛋糕。'],
                 ex=('现在几点？', 3),
                 items=[('你们几点吃蛋糕？', 2), ('你喜欢蛋糕吗？', 5), ('现在两点吗？', 1), ('你去哪儿？', 0), ('今天星期几？', 4)]),
        ],
    },
    6: {
        'theme': ('复习', 'fùxí', 'Review'),
        'A': [
            dict(k='l_pic3', code='u1-b6-l3',
                 ex=(['今天星期几？', '今天星期五。'], [D['Monday'], D['Friday'], D['Sunday']], 1),
                 items=[(['现在几点？', '现在十二点。'], [TU('seven_o_clock'), TU('two_o_clock'), TU('twelve_o_clock')], 2),
                        (['现在是几月？', '现在是六月。'], [TU('june'), TU('october'), TU('december')], 0),
                        (['你看什么？', '我看钟。'], [TU('calendar'), TU('clock'), TU('tv')], 1),
                        (['今天星期一吗？', '不是，今天星期天。'], [D['Saturday'], D['Monday'], D['Sunday']], 2),
                        (['你喜欢星期几？', '我喜欢星期六。'], [D['Saturday'], D['Thursday'], D['Tuesday']], 0)]),
            dict(k='l_txt3', code='u1-b6-l4',
                 ex=('一年有几个月？', ['今天星期五。', '一年有十二个月。', '现在七点。'], 1),
                 items=[('你几点去学校？', ['现在是六月。', '今天星期一。', '我八点去学校。'], 2),
                        ('现在是几月？', ['现在是十月。', '今天星期一。', '十二点。'], 0),
                        ('星期天，你去哪儿？', ['现在七点。', '我去游泳池。', '我的生日是三月。'], 1),
                        ('你的生日是几月？', ['对！', '今天星期六。', '我的生日是六月。'], 2),
                        ('现在几点？', ['现在两点。', '今天星期天。', '现在是一月。'], 0)]),
            dict(k='rep', code='u1-b6-noi', items=['今天星期六。', '现在两点。', '你看日历。', '我的生日是六月。']),
            dict(k='desc', items=[(TU('at_seven_o_clock_on_monday'), None, ['今天星期一。', '现在七点。']),
                                  (TG('birthday'), ['生日', '六月', '蛋糕'], None),
                                  (TU('look_at_the_calendar'), ['日历', '今天', '星期'], None),
                                  (TU('at_twelve_o_clock_on_sunday'), ['星期天', '十二点', '玩'], None)]),
        ],
        'B': [
            dict(k='trace', chars=[('几', 'jǐ'), ('今', 'jīn'), ('在', 'zài')], who='bong'),
            dict(k='r_pic6', pics=[TU('beach'), TU('seven_o_clock'), TU('pool'), TG('cake'), TU('look_at_the_calendar'), TU('june')],
                 ex=(('星期天，你去哪儿？', '我去游泳池。'), 2),
                 items=[(('星期六，你去哪儿？', '我去沙滩。'), 0), (('现在几点？', '现在七点。'), 1), (('十二点，你吃什么？', '我吃蛋糕。'), 3),
                        (('你的生日是几月？', '我的生日是六月。'), 5), (('你看什么？', '我看日历。'), 4)]),
            dict(k='r_cloze', bank=['很', '几', '和', '吗', '不', '呢'],
                 ex=('今天是星期六，我{}高兴。', 0),
                 items=[('今天星期一{}？', 3), ('现在{}点？', 1), ('我的生日是六月，你的{}？', 5), ('星期六{}星期天是周末。', 2), ('我{}去学校，今天是星期天。', 4)]),
            dict(k='order', items=[(['几', '今天', '星期'], '今天星期几？'), (['个月', '一年', '十二', '有'], '一年有十二个月。'),
                                   (['去', '八点', '学校', '我'], '我八点去学校。')]),
        ],
    },
}

# tên dạng bài cho bản của cô
NAMES = {'l_tick': 'YCT 2 · Nghe P1 · nghe cụm từ, nhìn tranh, đúng ✓ sai ✗', 'l_pic6': 'YCT 2 · Nghe P2 · nghe câu, chọn 1 trong 6 tranh (A–F)',
         'l_pic3': 'YCT 2 · Nghe P3 · nghe hội thoại, chọn 1 trong 3 tranh (A–C)', 'l_txt3': 'YCT 2 · Nghe P4 · nghe câu hỏi, chọn 1 trong 3 câu trả lời in sẵn',
         'r_tick': 'YCT 2 · Đọc P1 · tranh + cụm từ, đúng ✓ sai ✗', 'r_pic6': 'YCT 2 · Đọc P2 · đọc hội thoại, chọn 1 trong 6 tranh (A–F)',
         'r_match': 'YCT 2 · Đọc P3 · nối 5 câu hỏi với câu trả lời (A–F)', 'r_cloze': 'YCT 2 · Đọc P4 · chọn từ trong khung điền chỗ trống (A–F)',
         'rep': '口试 P1 · nghe và nói theo (听后重复)', 'ans': '口试 P2 · nghe câu hỏi và trả lời (听后回答)', 'desc': '口试 P3 · xem tranh, nói 2 câu (看图说话)',
         'partner': 'Nói đôi bạn (hỏi – đáp)', 'trace': 'Viết · 描红 từng nét trong ô 田字格', 'write': 'Viết · điền số bằng chữ Hán (có dải "How to write")',
         'order': 'Viết · sắp xếp thẻ từ thành câu rồi viết lại'}

def exercises(sess):
    """Danh sách bài của buổi theo đúng thứ tự trên 2 trang: [(số bài, trang, dict)]"""
    out = []; n = 0
    for part in ('A', 'B'):
        for e in EX[sess][part]:
            n += 1; out.append((n, part, e))
    return out

def L(n): return LET[n]

def answers(sess):
    """[(số bài, tên dạng, [đáp án từng câu])] cho bản của cô; câu mẫu không tính."""
    out = []
    for n, part, e in exercises(sess):
        k = e['k']
        if k in ('l_tick', 'r_tick'): a = ['✓' if ok else '✗' for _, _, ok in e['items']]
        elif k == 'l_pic6': a = [f"{L(i)} ({s})" for s, i in e['items']]
        elif k == 'l_pic3': a = [f"{L(i)} ({' → '.join(s)})" for s, _, i in e['items']]
        elif k == 'l_txt3': a = [f"{L(i)} ({o[i]})" for q, o, i in e['items']]
        elif k == 'r_pic6': a = [f"{L(i)} ({q} {an})" for (q, an), i in e['items']]
        elif k == 'r_match': a = [f"{L(i)} ({e['answers'][i]})" for q, i in e['items']]
        elif k == 'r_cloze': a = [f"{L(i)} {e['bank'][i]}" for s, i in e['items']]
        elif k == 'rep': a = list(e['items'])
        elif k == 'ans': a = [f"{q} → {m}" for _, q, m in e['items']]
        elif k == 'desc': a = [('mẫu: ' + ' '.join(m)) if m else ('gợi ý: ' + ' · '.join(c) + ' → nói 2 câu có các từ này') for _, c, m in e['items']]
        elif k == 'partner':
            a = [f"{e['pairs'][0][0]}  ↔  {e['pairs'][1][0]}"]
            if e.get('survey'): a.append('hỏi 3 bạn: ' + e['survey']['q'] + ' → ' + e['survey']['pre'] + '…' + e['survey']['post'] + ' (con viết đáp án của từng bạn, không chấm đúng sai)')
        elif k == 'trace': a = [f"{c}" for c, _ in e['chars']]
        elif k == 'write': a = [x[4] for x in e['items']]
        elif k == 'order': a = [s for _, s in e['items']]
        else: a = []
        out.append((n, k, a))
    return out

def n_items(sess):
    """Số câu (không tính câu mẫu) của buổi, để báo cho cô."""
    tot = 0
    for _, _, e in exercises(sess):
        k = e['k']
        if k in ('l_tick', 'l_pic6', 'l_pic3', 'l_txt3', 'r_tick', 'r_pic6', 'r_match', 'r_cloze', 'rep', 'ans', 'desc', 'write', 'order'): tot += len(e['items'])
        elif k == 'trace': tot += len(e['chars'])
        elif k == 'partner': tot += 2 + (e['survey']['n'] if e.get('survey') else 0)
    return tot

# ---------------------------------------------------------------- băng nghe: mô tả để wb_tracks.py ghép
def audio_specs():
    """{mã: dict(kind, ex, items, pause, title)} cho mọi bài có mã QR; 'ex' và từng 'items' là danh sách câu Trung phát liên tiếp."""
    out = {}
    TITLES = {'l_tick': 'YCT 2 · Listening 1', 'l_pic6': 'YCT 2 · Listening 2', 'l_pic3': 'YCT 2 · Listening 3', 'l_txt3': 'YCT 2 · Listening 4',
              'rep': '口试 1 · Listen and repeat', 'ans': '口试 2 · Listen and answer'}
    for sess in EX:
        for n, part, e in exercises(sess):
            k = e['k']; code = e.get('code')
            if not code: continue
            title = f'Session {sess} · {TITLES[k]}'
            if k == 'l_tick' and code == 'u1-b5-yct': continue          # băng cũ đã có sẵn, giữ nguyên
            if k == 'rep' and code == 'u1-b6-noi': continue            # băng cũ đã có sẵn, giữ nguyên
            if k == 'l_tick': out[code] = dict(kind='listen', title=title, ex=[e['ex'][1]], items=[[t] for _, t, _ in e['items']], pause=4.0)
            elif k == 'l_pic6': out[code] = dict(kind='listen', title=title, ex=[e['ex'][0]], items=[[s] for s, _ in e['items']], pause=5.0)
            elif k == 'l_pic3': out[code] = dict(kind='listen', title=title, ex=list(e['ex'][0]), items=[list(s) for s, _, _ in e['items']], pause=6.0)
            elif k == 'l_txt3': out[code] = dict(kind='listen', title=title, ex=[e['ex'][0]], items=[[q] for q, _, _ in e['items']], pause=8.0)
            elif k == 'rep': out[code] = dict(kind='repeat', title=title, items=list(e['items']))
            elif k == 'ans': out[code] = dict(kind='answer', title=title, items=[q for _, q, _ in e['items']])
    return out

def all_audio_lines():
    """Mọi câu Trung mà các băng mới và băng cũ cần phát (để biết câu nào chưa có giọng)."""
    ls = set()
    for sess in EX:
        for n, part, e in exercises(sess):
            k = e['k']
            if k == 'l_tick': ls |= {e['ex'][1]} | {t for _, t, _ in e['items']}
            elif k == 'l_pic6': ls |= {e['ex'][0]} | {s for s, _ in e['items']}
            elif k == 'l_pic3': ls |= set(e['ex'][0]) | {x for s, _, _ in e['items'] for x in s}
            elif k == 'l_txt3': ls |= {e['ex'][0]} | {q for q, _, _ in e['items']}
            elif k == 'rep': ls |= set(e['items'])
            elif k == 'ans': ls |= {q for _, q, _ in e['items']}
    try:                                   # các băng Bridge (nghe tiếng Trung) cũng cần giọng
        import wb_br
        ls |= set(wb_br.zh_lines())
    except ImportError: pass
    return sorted(ls)

# ---------------------------------------------------------------- kiểm tra chữ, pinyin
YCT150 = ('家学校商店房间医院北京中国人爸妈哥姐老师弟妹同学生朋友医手口眼睛头发耳朵鼻子个脚猫狗鸟鱼熊水牛奶米饭面条苹果茶香蕉包今天明现在月号星期点年分钟昨早上晚铅笔书包桌椅电视汉语名字气颜色钱里面边谢再见请不客对起没关系是有看吃喝去叫来做坐买画说话玩习睡觉床打爱喜欢认识得会要可以好多大小长高兴冷热漂亮红黄绿我你他她们这那哪谁什么几怎样一二三四五六七八九十两零岁块只很也真和比的吗了呢')

def allowed_chars():
    p = os.path.join(HERE, 'out', 'web_chars_1_12.txt')          # tạo bằng: node dump_chars.js
    web = open(p, encoding='utf-8').read() if os.path.exists(p) else ''
    return set(YCT150) | set(web.strip())

def _strings(o, acc):
    if isinstance(o, str): acc.append(o)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k in ('k', 'code', 'who', 'sub', 'guide', 'py'): continue
            _strings(v, acc)
    elif isinstance(o, (list, tuple)):
        for v in o: _strings(v, acc)

def zh_strings():
    acc = []
    for sess in EX:
        for _, _, e in exercises(sess): _strings({k: v for k, v in e.items() if k not in ('pics',)}, acc)
    out = []
    for s in acc:
        s = s.split(' (')[0]            # bỏ ghi chú tiếng Việt trong ngoặc của câu trả lời mẫu
        if re.search(r'[\u4e00-\u9fff]', s) and not s.startswith('tai-nguyen'): out.append(s)
    return sorted(set(out))

_TONE = {'a': 'aāáǎà', 'e': 'eēéěè', 'i': 'iīíǐì', 'o': 'oōóǒò', 'u': 'uūúǔù', 'ü': 'üǖǘǚǜ'}
_EXC = set('一不个吗呢的了们么欢子上')   # chữ được phép đổi thanh (biến điệu, thanh nhẹ)
def _base(s):
    import unicodedata
    out = ''
    for ch in s:
        if ch == 'ü' or ch in 'ǖǘǚǜ': out += 'ü'; continue
        d = unicodedata.normalize('NFD', ch)
        out += d[0]
    return out

def check_py(zh, py):
    """So pinyin viết tay với pypinyin; trả về thông báo lỗi hoặc None."""
    from pypinyin import pinyin, Style
    z = zh.replace('{}', '').replace('＿', '')
    chars = [c for c in z if re.match(r'[\u4e00-\u9fff]', c)]
    ref = [s[0] for s in pinyin(z, style=Style.TONE, errors='ignore')]
    if len(ref) != len(chars): return f'lệch số chữ ({len(ref)} vs {len(chars)})'
    rx = ''
    for c, syl in zip(chars, ref):
        if c == '儿': rx += '(?:r|[eēéěè]r)'; continue
        if c in _EXC:
            b = _base(syl)
            rx += ''.join(('[' + _TONE[ch] + ']') if ch in _TONE else re.escape(ch) for ch in b)
        else:
            rx += re.escape(syl)
    mine = py.lower().replace('{}', '')
    mine = re.sub(r"[\s'’…·.,?!，。？！、—\-_＿]", '', mine)
    if re.fullmatch(rx, mine): return None
    return f'pypinyin: {" ".join(ref)} | tay: {py}'

def check():
    bad = 0
    ok_chars = allowed_chars()
    for s in zh_strings():
        extra = {c for c in s if re.match(r'[\u4e00-\u9fff]', c) and c not in ok_chars}
        if extra: print('CHỮ NGOÀI DANH SÁCH:', s, ''.join(sorted(extra))); bad += 1
        if s not in PY and len(s) > 1 and not s.startswith(('＿', '（')):
            # các câu chỉ nghe (không in ra) không cần pinyin
            pass
    for zh, py in PY.items():
        m = check_py(zh, py)
        if m: print('PINYIN LỆCH:', zh, '|', m); bad += 1
    print('kiểm xong:', 'có', bad, 'lỗi' if bad else 'không lỗi')
    return bad

def cedict_words():
    p = '/usr/local/lib/python3.13/dist-packages/pycccedict/data/cedict_1_0_ts_utf-8_mdbg.txt.gz'
    if not os.path.exists(p): return {}
    words = {}
    for line in gzip.open(p, 'rt', encoding='utf-8'):
        if line.startswith('#'): continue
        m = re.match(r'(\S+) (\S+) \[([^\]]+)\] /(.+)/', line)
        if m:
            words.setdefault(m.group(1), (m.group(3), m.group(4))); words.setdefault(m.group(2), (m.group(3), m.group(4)))
    return words

def check_words():
    W = cedict_words()
    words = ['星期', '星期天', '游泳池', '沙滩', '贝壳', '周末', '日历', '学校', '喜欢', '蛋糕', '生日', '现在', '今天', '什么', '哪儿', '十二', '高兴', '蛋糕', '一年', '八点', '七点']
    miss = []
    for w in words:
        v = W.get(w)
        print(f'  {w}: {v[0] if v else "KHÔNG CÓ"}  {(v[1][:50] if v else "")}')
        if not v: miss.append(w)
    return miss

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'check': sys.exit(1 if check() else 0)
    elif cmd == 'words': check_words()
    elif cmd == 'lines':
        c = json.load(open(os.path.join(HERE, 'out', 'clips.json'), encoding='utf-8'))['zh']
        extra = {}
        ep = os.path.join(HERE, 'audio_zh', 'extra_clips.json')
        if os.path.exists(ep): extra = json.load(open(ep, encoding='utf-8'))
        have = [t for t in all_audio_lines() if t in c or t in extra]; miss = [t for t in all_audio_lines() if t not in c and t not in extra]
        print('tổng', len(all_audio_lines()), '· đã có giọng', len(have), '· CẦN THU', len(miss))
        for t in miss: print(' ', t)
    elif cmd == 'count':
        for s in EX: print(s, n_items(s), 'câu ·', len(exercises(s)), 'bài')
    else:
        print(__doc__)
