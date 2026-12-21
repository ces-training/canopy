"""Bản của cô (tiếng Việt): hướng dẫn, đáp án, lời nghe. Không phát cho con.  python3 wb_u1_co.py → out/wb_u1_co.html"""
import os
from wb_lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')

def t(rows, head=None):
    h = ''.join(f'<th>{c}</th>' for c in head) if head else ''
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table>{("<tr>" + h + "</tr>") if head else ""}{b}</table>'

def zh_ex(sess):
    import wb_zh
    return wb_zh.exercises(sess)

def zh_n(sess):
    import wb_zh
    return wb_zh.n_items(sess)

def _n_items(sess):
    import wb_en
    return sum(len(a) for _, k, a in wb_en.answers(sess) if k != 'about')

ZH_OLD = {'u1-b5-yct': 'YCT 2 · Nghe P1 (đúng ✓ sai ✗)', 'u1-b6-noi': '口试 P1 (nghe, nói theo)'}

def zh_codes(sess):
    """các mã Trung của một buổi, theo thứ tự trên trang: [(mã, mô tả ngắn)]"""
    import wb_zh
    SH = {'l_tick': 'Nghe P1 ✓ ✗', 'l_pic6': 'Nghe P2 chọn 1/6 tranh', 'l_pic3': 'Nghe P3 hội thoại, 3 tranh', 'l_txt3': 'Nghe P4 chọn câu trả lời',
          'rep': '口试 nghe, nói theo', 'ans': '口试 nghe, trả lời'}
    out = []
    for n, part, e in wb_zh.exercises(sess):
        if e.get('code'): out.append((e['code'], SH[e['k']]))
    return out

def br_codes(sess):
    """mã nghe của trang Bridge một buổi: [(mã, mô tả ngắn)]"""
    import wb_br
    out = []
    for c, sp in wb_br.audio_specs().items():
        if sp['sess'] == sess: out.append((c, f"Buổi {sess} · trang Bridge 英中桥 · Mức {'123'['wps'.index(sp['lv'])]} ({ {'w': 'từ', 'p': 'cụm từ', 's': 'câu'}[sp['lv']] }) · nghe {'Anh' if sp['lang'] == 'en' else 'Trung'}"))
    return sorted(out)

def QRS():
    rows = [
        ('u1-tu', 'Nghe ngấm cả unit: Anh rồi Trung (trang mở unit)'), ('u1-b3-tu', 'Buổi 3: thứ trong tuần (góc trang Anh 1)'), ('u1-b4-tu', 'Buổi 4: tháng, lịch'),
        ('u1-b5-tu', 'Buổi 5: giờ chẵn'), ('u1-b6-tu', 'Buổi 6: hỏi – đáp ôn unit'), ('u1-b5-nghe', 'Starters · Nghe phần 2 (nghe, viết số): bài 2 buổi 5'),
        ('u1-check', 'Check-up 1: chính tả đôi bạn')]
    for sess in (3, 4, 5, 6):
        cs = zh_codes(sess)
        rows.append(('<br>'.join(c for c, _ in cs), f'Buổi {sess} · trang 听说 (tiếng Trung):<br>' + '<br>'.join(d for _, d in cs)))
        bs = br_codes(sess)
        rows.append(('<br>'.join(c for c, _ in bs), '<br>'.join(d for _, d in bs)))
    rows += [('u1-r-all', 'SÁCH ĐỌC · bìa: cả 7 truyện, có tiếng "ding" khi lật tranh'), ('u1-r-all-plain', 'SÁCH ĐỌC · cả 7 truyện, không có tiếng ding, để nghe liền một mạch'),
             ('u1-r1 … u1-r7b', 'SÁCH ĐỌC · mỗi trang truyện một mã (truyện 3 và 7 dài 2 trang nên có mã a và b)')]
    return ''.join(f'<tr><td class="key">{c}</td><td>{d}</td></tr>' for c, d in rows)

def _guide_body():
    import wb_en
    body = (
        '<div class="vi"><h2>Workbook Canopy · Unit 1 · BẢN MẪU (đã làm lại 19/12)</h2>'
        '<div class="note">Bản của cô, không phát cho con. Trang của con không có chữ tiếng Việt: lời dặn bằng tiếng Anh (trang Anh) và tiếng Trung kèm pinyin (trang Trung).</div>'
        '<h3>Bộ học liệu Unit 1 gồm 3 phần</h3><ul>'
        '<li><b>Sách đọc (Reader) A5, 16 trang:</b> 7 truyện của web (ngày 5–10 và 12) theo đúng thứ tự, đủ cảnh, mỗi cảnh một hàng: tranh, câu Anh, câu Trung, pinyin; mã QR trên bìa và ở từng trang truyện. Truyện 7 (ngày 12) là truyện ôn, đã gộp ngày 11 vì ngày 11 nằm trọn trong ngày 12. Thêm trang từ vựng, trang vẽ và kể, trang kể lại, nhật ký đọc.</li>'
        '<li><b>Workbook A4, 24 trang cho con:</b> bìa, trang mở unit, 4 buổi × (2 trang Anh + 1 trang Bridge 英中桥 chuyển ngữ + 2 trang Trung: 听说 nghe–nói và 读写 đọc–viết), Check-up 1 và trang đáp án cho bạn chấm.</li>'
        '<li><b>Bản của cô (file này):</b> hướng dẫn, đáp án Anh – Trung, lời nghe.</li></ul>'
        '<h3>Khuôn mỗi buổi: 2 trang Anh, 1 trang Bridge, 2 trang Trung</h3>'
        + t([['3', 'Ngày 5–6', 'Thứ trong tuần: Monday–Sunday, weekend, beach, pool', f'{_n_items(3)} câu · 9 bài', f'{zh_n(3)} câu · {len(zh_ex(3))} bài'],
             ['4', 'Ngày 7–8', 'Tháng, lịch: January, March, June, October, December, month, year, calendar', f'{_n_items(4)} câu · 9 bài', f'{zh_n(4)} câu · {len(zh_ex(4))} bài'],
             ['5', 'Ngày 9–10', "Giờ chẵn: seven / twelve / one / two o'clock, what time, cake", f'{_n_items(5)} câu · 9 bài (có 1 bài nghe)', f'{zh_n(5)} câu · {len(zh_ex(5))} bài'],
             ['6', 'Ngày 11–12', 'Ôn unit: ngày – tháng – giờ, hỏi – đáp', f'{_n_items(6)} câu · 9 bài', f'{zh_n(6)} câu · {len(zh_ex(6))} bài']],
            ['Buổi', 'Ngày web', 'Nội dung (từ web Canopy)', '2 trang Anh (không tính câu viết về em)', '2 trang Trung'])

        + '<h3>Dạng bài tiếng Anh: đủ 5 phần Đọc–Viết của Starters, thêm bài nâng cao</h3><ul>'
        '<li><b>P1 · tick ✓ ✗</b> (nhìn tranh, đọc câu) · <b>P2 · yes / no</b> (một tranh cảnh, 5 câu) · <b>P3 · xếp chữ cái</b> thành từ · <b>P4 · điền từ trong khung</b> (đoạn văn, có từ thừa) · <b>P5 · đọc truyện 3 tranh, trả lời 1–3 từ</b>. Mỗi buổi có đủ các dạng này.</li>'
        '<li><b>Nâng cao (hơn mức Starters một bậc):</b> sắp xếp từ thành câu hoàn chỉnh; hoàn thành hội thoại không có khung từ gợi ý; viết 3 câu về em (có đầu câu cho sẵn); buổi 6 có nối câu hỏi với câu trả lời.</li>'
        '<li><b>Look and write</b> (buổi 3, 4, 5): tô chữ mờ, rồi tự viết lại cho từ đã học. Buổi 5 có <b>Listen and write a number (Nghe P2)</b>.</li>'
        '<li>Mỗi bài có 1 câu mẫu (nhãn <i>example</i>). Hình dạng và lời dặn giống đề thi để con quen đề.</li></ul>'
        '<h3>Trang Bridge 英中桥 (1 trang mỗi buổi, đứng ngay trước hai trang chỉ có tiếng Trung)</h3><ul>'
        '<li><b>Vì sao có trang này:</b> concept của khoá là chuyển ngữ, tiếng Anh làm điểm tựa cho tiếng Trung. Trước khi con sang trang chỉ có tiếng Trung, con làm một trang nối nghĩa qua lại Anh ↔ Trung để thấy hai ngôn ngữ cùng nói một ý.</li>'
        '<li><b>Khuôn:</b> 3 mức theo thang BRIDGE của web: Mức 1 từ, Mức 2 cụm từ, Mức 3 câu. Mỗi mức có 1 bài nghe (mã QR, mỗi câu phát 2 lần) và 1 bài đọc, đủ hai chiều Anh → Trung và Trung → Anh. Bài đọc cuối là "hai câu Anh – Trung, cùng nghĩa ✓ hay khác nghĩa ✗", trong đó có câu bẫy đảo nghĩa (ví dụ "không phải hai giờ, là một giờ" đặt cạnh "không phải một giờ, là hai giờ"). Buổi 6 thêm bài <b>ý chính</b> (Mức 4: đọc đoạn 2 câu tiếng Trung, chọn tiêu đề tiếng Anh) và bỏ bài đọc từ để vừa một trang A4.</li>'
        '<li><b>Cách làm:</b> khung thẻ A–H nằm ở một ngôn ngữ; con nghe hoặc đọc ở ngôn ngữ kia rồi ghi chữ cái vào ô. Mỗi bài 5 câu và 1 câu mẫu, 30 câu mỗi buổi. Trang không có tiếng Việt, mọi chữ Trung đều có pinyin. Một dòng nghe chỉ có một ngôn ngữ (không trộn Anh với Trung).</li>'
        '<li><b>Từ và câu:</b> chỉ lấy từ vốn của buổi đó và các buổi trước (kiểm tự động: 0 chữ Hán ngoài danh sách). Đáp án ở 2 trang "Đáp án Bridge", lời nghe ở trang "Lời nghe Bridge".</li></ul>'
        '<h3>Trang Trung (2 trang mỗi buổi): đủ nghe, nói, đọc, viết theo YCT 2 và YCT 口试 sơ cấp (trình độ Canopy)</h3><ul>'
        '<li><b>Trang 听说 (nghe, nói):</b> 2 bài nghe đúng khuôn đề YCT 2 (mã QR ở góc từng bài; mỗi câu phát 2 lần) + 口试 nghe và nói theo / nghe và trả lời / xem tranh nói 2 câu + hỏi đáp đôi bạn. Bài nghe chỉ có tranh, không in chữ, để con phải nghe thật.</li>'
        '<li><b>Trang 读写 (đọc, viết):</b> 2 bài đọc đúng khuôn YCT 2 (tranh ✓ ✗, đọc hội thoại chọn tranh, nối câu hỏi với câu trả lời, chọn từ điền chỗ trống) + viết: 描红 từng nét, viết số hoặc chữ vào ô, buổi 6 có xếp từ thành câu rồi viết lại.</li>'
        '<li><b>Xoay vòng 4 buổi:</b> mỗi buổi có 2 bài nghe và 2 bài đọc; mỗi dạng của YCT 2 xuất hiện 2 lần trong 4 buổi (bảng ở trang "Căn cứ tiếng Trung"). Bài nói (口试) và đôi bạn không chấm đúng sai: con tự tick ✓ khi đã nói.</li>'
        '<li>Đề thi thật có 5 câu mỗi phần; ở đây mỗi bài 5 câu (nói theo 4–5 câu), kèm câu mẫu (nhãn <i>example</i>) và pinyin trên mọi chữ Trung.</li>'
        '<li>Cuối unit: <b>Check-up 1</b> (8 mục, đôi bạn chấm chéo 0–2, tổng /16, sao) và trang đáp án cho bạn chấm.</li>'
        '<li>Chữ Hán tập viết ở Unit 1: 星 期 天 月 年 日 点 钟 几 今 在; số viết ở bài 写一写 (buổi 3–5) và Check-up: 一 二 三 四 五 六 七 十. Mọi chỗ viết chữ Hán đều dùng cùng một kiểu hiện nét: dòng từng nét (ô thứ k có k nét đầu, nét mới tô đỏ) ở bài 描一描，写一写, dải "How to write" ở bài 写一写 buổi 3–5 (cho đúng các số trong đề, không lộ đáp án từng câu), và dòng từng nét cạnh đáp án 三 七 六 ở trang đáp án đôi bạn để bạn chấm (đề Check-up không có dải này để không lộ đáp án). Thứ tự nét lấy từ dữ liệu hanzi-writer-data (giấy phép Arphic Public License, chép kèm trong cong-cu/workbook/hanzi/).</li></ul>'
        '</div>')
    return body

def p_guide():
    b = _guide_body(); i = b.index('<h3>Trang Bridge')
    return page(b[:i] + '</div>', 'Hướng dẫn cô', 'Workbook Canopy · Unit 1 · bản mẫu', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_guide2():
    b = _guide_body(); i = b.index('<h3>Trang Bridge')
    return page('<div class="vi"><h2>Hướng dẫn (tiếp) · trang Bridge và trang Trung</h2>' + b[i:], 'Hướng dẫn cô (tiếp)', 'Workbook Canopy · Unit 1 · bản mẫu', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def _en_tables(sessions):
    import wb_en
    out = ''
    for s in sessions:
        S = wb_en.SESS[s]; rows = []
        for n, kind, a in wb_en.answers(s):
            if kind == 'about':
                txt = 'bài mở, không chấm đúng sai. Gợi ý khi chấm: ' + ' / '.join(a)
            elif kind == 'tick':
                txt = ' '.join(f'{i} {x}' for i, x in enumerate(a, 1))
            else:
                txt = ' · '.join(f'<b>{i}</b> {E(str(x))}' for i, x in enumerate(a, 1))
            rows.append([n, wb_en.NAMES[kind], txt])
        out += f'<h3>Buổi {s} · {S["title"]} · 2 trang Anh</h3>' + t(rows, ['Bài', 'Dạng', 'Đáp án (câu mẫu không tính)'])
    return out

def p_ans1():
    body = '<div class="vi"><h2>Đáp án tiếng Anh · Buổi 3 và 4</h2>' + _en_tables((3, 4)) + \
           '<div class="note">Đáp án tạo tự động từ cùng dữ liệu với trang của con (wb_en.py) nên không lệch nhau. Câu có nhiều đáp án đúng: chấp nhận mọi từ trong ngoặc.</div></div>'
    return page(body, 'Đáp án Anh', 'Buổi 3–4', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_ans1b():
    body = ('<div class="vi"><h2>Đáp án tiếng Anh · Buổi 5 và 6, và Check-up 1</h2>' + _en_tables((5, 6))
            + '<h3>Check-up 1 · đáp án (cũng in ở trang "Partner key" cho bạn chấm)</h3>'
            + t([['Mục 1', 'Saturday'], ['Mục 2', 'October'], ['Mục 3', "It's two o'clock."], ['Mục 4', "It's Friday."], ['Mục 5', '三'], ['Mục 6', '七'], ['Mục 7', '六'],
                 ['Mục 8', '读 现在是十月。 Xiànzài shì shíyuè.']]) + '</div>')
    return page(body, 'Đáp án Anh và Check-up', 'Buổi 5–6', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def _zh_tables(sessions):
    import wb_zh
    out = ''
    for sess in sessions:
        th = wb_zh.EX[sess]['theme']; A = len(wb_zh.EX[sess]['A'])
        rows = []
        for n, kind, a in wb_zh.answers(sess):
            part = '听说' if n <= A else '读写'
            if kind in ('rep', 'write', 'order', 'trace', 'desc', 'partner', 'ans'):
                txt = ' · '.join(E(str(x)) for x in a)
            elif kind in ('l_tick', 'r_tick'):
                txt = ' '.join(f'{i} {x}' for i, x in enumerate(a, 1))
            else:
                txt = ' · '.join(f'<b>{i}</b> {E(str(x))}' for i, x in enumerate(a, 1))
            rows.append([f'<span style="white-space:nowrap">{n} · {part}</span>', wb_zh.NAMES[kind], txt])
        out += f'<h3>Buổi {sess} · {th[0]} · {th[2]}</h3>' + t(rows, ['Bài', 'Dạng', 'Đáp án (câu mẫu không tính)'])
    return out

def p_ans_zh1():
    body = ('<div class="vi"><h2>Đáp án tiếng Trung · Buổi 3 và 4 (2 trang Trung mỗi buổi)</h2>' + _zh_tables((3, 4)) +
            '<div class="note">Tạo tự động từ cùng dữ liệu với trang của con (wb_zh.py) nên không lệch nhau. Bài nói (口试, đôi bạn) và bài "hỏi 3 bạn" không chấm đúng sai.</div></div>')
    return page(body, 'Đáp án Trung', 'Buổi 3–4', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_ans_zh2():
    body = ('<div class="vi"><h2>Đáp án tiếng Trung · Buổi 5 và 6 (2 trang Trung mỗi buổi)</h2>' + _zh_tables((5, 6))
            + '</div>')
    return page(body, 'Đáp án Trung', 'Buổi 5–6', 'Cô', foot='Bản của cô – không phát cho con', name=False)

LVN = {'w': 'Mức 1 · Từ', 'p': 'Mức 2 · Cụm từ', 's': 'Mức 3 · Câu', 'g': 'Mức 4 · Ý chính'}
DIR = {'ez': 'Anh → Trung', 'ze': 'Trung → Anh'}

def _br_tables(sessions):
    import wb_br
    out = ''
    for sess in sessions:
        th = wb_br.THEME[sess]; rows = []
        for n, kind, a in wb_br.answers(sess):
            e = wb_br.EX[sess][n - 1]
            nm = LVN[e['lv']] + ' · ' + {'lis': 'Nghe', 'rd': 'Đọc', 'same': 'Đọc ✓ ✗'}[kind] + ('' if kind == 'same' else ' · ' + DIR[e['dir']])
            if kind == 'same': txt = ' · '.join(f'<b>{i}</b> {x[:1]}' for i, x in enumerate(a, 1))
            else: txt = ' · '.join(f'<b>{i}</b> {E(str(x))}' for i, x in enumerate(a, 1))
            rows.append([n, nm, txt])
        out += f'<h3>Buổi {sess} · {th[0]} · {th[2]} · trang Bridge</h3>' + t(rows, ['Bài', 'Dạng', 'Đáp án (câu mẫu không tính)'])
    return out

def p_ans_br1():
    body = ('<div class="vi"><h2>Đáp án Bridge 英中桥 · Buổi 3 và 4</h2>' + _br_tables((3, 4)) +
            '<div class="note">Tạo tự động từ cùng dữ liệu với trang của con (wb_br.py). Bài nghe và bài đọc ghi chữ cái thẻ (kèm chữ trên thẻ); bài "cùng nghĩa" ghi ✓ cùng nghĩa hoặc ✗ khác nghĩa.</div></div>')
    return page(body, 'Đáp án Bridge', 'Buổi 3–4', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_ans_br2():
    body = ('<div class="vi"><h2>Đáp án Bridge 英中桥 · Buổi 5 và 6</h2>' + _br_tables((5, 6)) + '</div>')
    return page(body, 'Đáp án Bridge', 'Buổi 5–6', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_zh_basis():
    import wb_zh
    SHORT = [('l_tick', 'YCT 2 Nghe P1 · ✓ ✗'), ('l_pic6', 'Nghe P2 · chọn 1 trong 6 tranh'), ('l_pic3', 'Nghe P3 · hội thoại, chọn 1 trong 3 tranh'), ('l_txt3', 'Nghe P4 · câu hỏi, chọn câu trả lời in sẵn'),
             ('r_tick', 'Đọc P1 · ✓ ✗'), ('r_pic6', 'Đọc P2 · hội thoại, chọn tranh'), ('r_match', 'Đọc P3 · nối hỏi – đáp'), ('r_cloze', 'Đọc P4 · điền từ trong khung'),
             ('rep', '口试 P1 · nghe, nói theo'), ('ans', '口试 P2 · nghe, trả lời'), ('desc', '口试 P3 · xem tranh nói 2 câu'), ('partner', 'Đôi bạn hỏi – đáp'),
             ('trace', 'Viết · 描红 từng nét'), ('write', 'Viết · số vào ô (How to write)'), ('order', 'Viết · xếp thẻ từ thành câu')]
    has = {}
    for sess in wb_zh.EX:
        for _, _, e in wb_zh.exercises(sess): has.setdefault(e['k'], []).append(sess)
    rot = t([[nm, ' · '.join(f'B{x}' if x in has.get(k, []) else '–' for x in (3, 4, 5, 6))] for k, nm in SHORT], ['Dạng bài', 'Buổi 3 · Buổi 4 · Buổi 5 · Buổi 6'])
    body = (
        '<div class="vi"><h2>Căn cứ tiếng Trung (để cô quyết)</h2>'
        '<h3>Dạng bài từng buổi (xoay vòng: mỗi dạng YCT 2 hai lần trong 4 buổi)</h3>' + rot +
        '<h3>Chữ, pinyin, từ và giọng đã kiểm thế nào</h3><ul>'
        '<li><b>Chữ Hán:</b> mọi chữ trong bài đều thuộc 150 từ YCT 1–2 hoặc đã học trên web ngày 1–12 (175 chữ). Chương trình kiểm tự động: 0 chữ ngoài danh sách. Từ chưa dạy trên web (như 起床, 睡觉, 学习, 昨天, 也, 午饭) cố ý tránh.</li>'
        '<li><b>Pinyin:</b> đối chiếu từng câu với thư viện pypinyin; chữ đổi thanh (一 không, 不, 个, thanh nhẹ 吗 呢 的 了 们 么 欢 子) và 儿 (nǎr) cô duyệt tay. Viết liền tháng như web: liùyuè, shí\'èryuè.</li>'
        '<li><b>Từ ghép tra CC-CEDICT:</b> 星期天, 游泳池, 沙滩, 贝壳, 周末, 日历, 学校, 喜欢, 蛋糕, 生日, 现在, 今天, 什么, 哪儿, 十二, 高兴 đều có mục từ. 一年, 七点, 八点 ghép theo quy tắc, không cần mục riêng.</li>'
        '<li><b>Giọng mới:</b> 28 câu Trung chưa có clip (19 câu cho trang Trung, 9 câu cho trang Bridge: 一年, 五分钟, 八点, 十二个月, 去沙滩, 吃蛋糕, 我的生日, 看钟, 这个月) được đọc bằng đúng giọng web Canopy (Gemini, zh-cn-techagent-1); nhận dạng giọng nói nghe lại: 26/28 khớp từng chữ. 我看钟。 và 看钟 được nghe ra 我看中。 và 看中。 (钟 và 中 cùng đọc zhōng; tranh và ngữ cảnh đã rõ là cái đồng hồ). Mọi câu khác dùng lại clip có sẵn; mọi dòng tiếng Anh của băng Bridge đều là clip Anh có sẵn (không thu mới).</li>'
        '<li><b>Từ ghép của trang Bridge tra CC-CEDICT:</b> 一月, 三月, 六月, 十月, 十二月, 今天, 几点, 周末, 学校, 日历, 时间, 星期一…星期六 có mục từ; các cụm ghép theo quy tắc (一年, 七点, 五分钟, 去沙滩, 吃蛋糕, 我的生日, 看钟, 这个月, 十二个月…) kiểm từng chữ và pinyin bằng pypinyin, chữ đổi thanh (一 不 个 上…) cô duyệt tay.</li>'
        '<li><b>Câu bẫy ✓ ✗ ở trang Bridge:</b> mỗi buổi 2–3 cặp Anh – Trung khác nghĩa (đảo ý hoặc đổi một chi tiết, ví dụ 现在不是两点，是一点。 đặt cạnh "It\'s one o\'clock, not two o\'clock."); cô soát lại mỗi cặp trước khi in.</li>'
        '<li><b>Chi phí khoá:</b> ước tính khoảng 0,009 USD cho 28 câu và kiểm nghe, trần đã duyệt 0,15 USD (Bridge được duyệt riêng 20/12); không vẽ tranh mới (dùng lại tranh có sẵn).</li></ul></div>')
    return page(body, 'Căn cứ tiếng Trung', 'Workbook Canopy · Unit 1', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def _zh_scripts():
    import wb_zh
    ZSP = {'u1-b5-yct': dict(kind='listen', title='Session 5 · YCT 2 · Listening 1 (băng cũ)', ex=['七点'], items=[['十二点'], ['一点钟'], ['两点'], ['一点钟'], ['星期三']], pause=4.0),
           'u1-b6-noi': dict(kind='repeat', title='Session 6 · 口试 1 · Listen and repeat (băng cũ)', items=['今天星期六。', '现在两点。', '你看日历。', '我的生日是六月。'])}
    sp = dict(ZSP); sp.update(wb_zh.audio_specs())
    rows = []
    RK = {'l1': 0, 'yct': 0, 'l2': 1, 'l3': 0, 'l4': 1, 'rep': 4, 'noi': 4, 'ans': 5}
    for code in sorted(sp, key=lambda c: (c[:5], RK[c[6:]])):
        x = sp[code]
        if x['kind'] == 'listen':
            line = '<i>vd</i> ' + ' / '.join(x['ex']) + ' &nbsp;·&nbsp; ' + ' &nbsp;·&nbsp; '.join(f'<b>{i}</b> ' + ' / '.join(p) for i, p in enumerate(x['items'], 1))
            how = f'ding, mỗi câu phát 2 lần, nghỉ {x["pause"]:g} giây'
        elif x['kind'] == 'repeat':
            line = ' &nbsp;·&nbsp; '.join(f'<b>{i}</b> {z}' for i, z in enumerate(x['items'], 1)); how = 'nghe, nghỉ 4 giây để con nói theo, nghe lại'
        else:
            line = ' &nbsp;·&nbsp; '.join(f'<b>{i}</b> {z}' for i, z in enumerate(x['items'], 1)); how = 'nghe câu hỏi, nghỉ 6 giây để con trả lời, nghe lại'
        rows.append([f'<span style="white-space:nowrap">{code}</span>', how, line])
    return t(rows, ['Mã', 'Cách phát', 'Lời nghe (nhiều câu trong một mục = phát liền nhau)'])

def _br_scripts():
    import wb_br
    rows = []
    for code, x in sorted(wb_br.audio_specs().items()):
        line = '<i>vd</i> ' + ' / '.join(x['ex']) + ' &nbsp;·&nbsp; ' + ' &nbsp;·&nbsp; '.join(f'<b>{i}</b> ' + ' / '.join(p) for i, p in enumerate(x['items'], 1))
        how = f"ding, phát tiếng {'Anh' if x['lang'] == 'en' else 'Trung'}, mỗi câu 2 lần, nghỉ {x['pause']:g} giây"
        rows.append([f'<span style="white-space:nowrap">{code}</span>', how, E(line) if False else line])
    return t(rows, ['Mã', 'Cách phát', 'Lời nghe (mỗi câu một dòng nghe, chỉ một ngôn ngữ)'])

def p_script():
    qrs = QRS()
    body = (
        '<div class="vi"><h2>Mã QR và lời nghe của các track bài thi</h2>'
        '<h3>Mã QR → trang nghe (dùng lại giọng đã có, không tốn khoá)</h3>'
        + f'<table><tr><th>Mã</th><th>Nội dung</th></tr>{qrs}</table>'
        '<div class="note">Địa chỉ nghe: ' + E(qr_url('<mã>')) + '. Track ghép từ giọng đã duyệt của web Canopy (Anh: Despina, Trung: giọng đã nghe kiểm). Trang nghe nằm ở thư mục nghe/ của kho canopy và chỉ chạy khi web đã đẩy lên Pages.</div>'
        '</div>')
    return page(body, 'Mã QR và lời nghe', 'Workbook Canopy · Unit 1', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_script_br():
    body = ('<div class="vi"><h2>Lời nghe: băng Anh của buổi 5, Check-up 1 và các băng Bridge 英中桥 (12 băng)</h2>'
            '<h3>u1-b5-nghe · Starters Nghe phần 2 (mỗi câu phát 2 lần, trả lời bằng số)</h3>'
            + t([['Ví dụ', "It's seven o'clock. → 7"], ['1', "It's two o'clock now. → 2"], ['2', "At twelve o'clock, we have some cake. → 12"],
                 ['3', "It's not two o'clock. It's one o'clock. → 1"], ['4', 'How many months? Twelve months! → 12'], ['5', "Seven o'clock? Oh no! Five minutes, Bông! Time for school! → 5 (số 7 là mồi nhiễu)"]])
            + '<div class="note"><b>u1-check</b> · Check-up 1, chính tả đôi bạn: 1 Saturday · 2 October (mỗi từ đọc 2 lần, nghỉ 6 giây).</div>'
            '<h3>Các băng Bridge: u1-bN-br1 / br2 / br3</h3>' + _br_scripts() +
            '<div class="note">Mỗi bài nghe: một tiếng ding, câu mẫu, rồi 5 câu; mỗi câu phát 2 lần rồi nghỉ cho con chọn thẻ. Đáp án nằm ở "Đáp án Bridge". Băng nghe chỉ có một ngôn ngữ nên con luôn phải đối chiếu sang ngôn ngữ còn lại trên khung thẻ.</div></div>')
    return page(body, 'Lời nghe Anh và Bridge', 'Buổi 3–6', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_script_zh():
    body = '<div class="vi"><h2>Lời nghe các băng tiếng Trung (14 băng, buổi 3–6)</h2>' + _zh_scripts() + '</div>'
    return page(body, 'Lời nghe tiếng Trung', 'Buổi 3–6', 'Cô', foot='Bản của cô – không phát cho con', name=False)

if __name__ == '__main__':
    open(os.path.join(OUT, 'wb_u1_co.html'), 'w', encoding='utf-8').write(doc(
        p_guide() + p_guide2() + p_ans1() + p_ans1b() + p_ans_zh1() + p_ans_zh2() + p_ans_br1() + p_ans_br2() + p_zh_basis() + p_script() + p_script_zh() + p_script_br(), 'Canopy Workbook Unit 1 – ban cua co'))
    print('đã ghi out/wb_u1_co.html')
