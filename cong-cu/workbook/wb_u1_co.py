"""Bản của cô (tiếng Việt): hướng dẫn, đáp án, lời nghe. Không phát cho con.  python3 wb_u1_co.py → out/wb_u1_co.html"""
import os
from wb_lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')

def t(rows, head=None):
    h = ''.join(f'<th>{c}</th>' for c in head) if head else ''
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table>{("<tr>" + h + "</tr>") if head else ""}{b}</table>'

def _n_items(sess):
    import wb_en
    return sum(len(a) for _, k, a in wb_en.answers(sess) if k != 'about')

def QRS():
    return ''.join(f'<tr><td class="key">{c}</td><td>{d}</td></tr>' for c, d in [
        ('u1-tu', 'Nghe ngấm cả unit: Anh rồi Trung (trang mở unit)'), ('u1-b3-tu', 'Buổi 3: thứ trong tuần (góc trang Anh 1)'), ('u1-b4-tu', 'Buổi 4: tháng, lịch'),
        ('u1-b5-tu', 'Buổi 5: giờ chẵn'), ('u1-b6-tu', 'Buổi 6: hỏi – đáp ôn unit'), ('u1-b5-nghe', 'Starters · Nghe phần 2 (nghe, viết số): bài 2 buổi 5'),
        ('u1-b5-yct', 'YCT 2 · Nghe phần 1 (đúng ✓ sai ✗): trang Trung buổi 5'), ('u1-b6-noi', 'YCT 口试 phần 1 (nghe, nói theo): trang Trung buổi 6'),
        ('u1-check', 'Check-up 1: chính tả đôi bạn'),
        ('u1-r-all', 'SÁCH ĐỌC · bìa: cả 7 truyện, có tiếng "ding" khi lật tranh'), ('u1-r-all-plain', 'SÁCH ĐỌC · cả 7 truyện, không có tiếng ding, để nghe liền một mạch'),
        ('u1-r1 … u1-r7b', 'SÁCH ĐỌC · mỗi trang truyện một mã (truyện 3 và 7 dài 2 trang nên có mã a và b)')])

def p_guide():
    import wb_en
    body = (
        '<div class="vi"><h2>Workbook Canopy · Unit 1 · BẢN MẪU (đã làm lại 19/12)</h2>'
        '<div class="note">Bản của cô, không phát cho con. Trang của con không có chữ tiếng Việt: lời dặn bằng tiếng Anh (trang Anh) và tiếng Trung kèm pinyin (trang Trung).</div>'
        '<h3>Bộ học liệu Unit 1 gồm 3 phần</h3><ul>'
        '<li><b>Sách đọc (Reader) A5, 16 trang:</b> 7 truyện của web (ngày 5–10 và 12) theo đúng thứ tự, đủ cảnh, mỗi cảnh một hàng: tranh, câu Anh, câu Trung, pinyin; mã QR trên bìa và ở từng trang truyện. Truyện 7 (ngày 12) là truyện ôn, đã gộp ngày 11 vì ngày 11 nằm trọn trong ngày 12. Thêm trang từ vựng, trang vẽ và kể, trang kể lại, nhật ký đọc.</li>'
        '<li><b>Workbook A4, 16 trang cho con:</b> bìa, trang mở unit, 4 buổi × (2 trang Anh + 1 trang Trung), Check-up 1 và trang đáp án cho bạn chấm.</li>'
        '<li><b>Bản của cô (file này):</b> hướng dẫn, đáp án Anh – Trung, lời nghe.</li></ul>'
        '<h3>Khuôn mỗi buổi: 2 trang Anh + 1 trang Trung</h3>'
        + t([['3', 'Ngày 5–6', 'Thứ trong tuần: Monday–Sunday, weekend, beach, pool', f'{_n_items(3)} câu · 9 bài'],
             ['4', 'Ngày 7–8', 'Tháng, lịch: January, March, June, October, December, month, year, calendar', f'{_n_items(4)} câu · 9 bài'],
             ['5', 'Ngày 9–10', "Giờ chẵn: seven / twelve / one / two o'clock, what time, cake", f'{_n_items(5)} câu · 9 bài (có 1 bài nghe)'],
             ['6', 'Ngày 11–12', 'Ôn unit: ngày – tháng – giờ, hỏi – đáp', f'{_n_items(6)} câu · 9 bài']],
            ['Buổi', 'Ngày web', 'Nội dung (từ web Canopy)', 'Trang Anh (không tính câu viết về em)'])
        + '<h3>Dạng bài tiếng Anh: đủ 5 phần Đọc–Viết của Starters, thêm bài nâng cao</h3><ul>'
        '<li><b>P1 · tick ✓ ✗</b> (nhìn tranh, đọc câu) · <b>P2 · yes / no</b> (một tranh cảnh, 5 câu) · <b>P3 · xếp chữ cái</b> thành từ · <b>P4 · điền từ trong khung</b> (đoạn văn, có từ thừa) · <b>P5 · đọc truyện 3 tranh, trả lời 1–3 từ</b>. Mỗi buổi có đủ các dạng này.</li>'
        '<li><b>Nâng cao (hơn mức Starters một bậc):</b> sắp xếp từ thành câu hoàn chỉnh; hoàn thành hội thoại không có khung từ gợi ý; viết 3 câu về em (có đầu câu cho sẵn); buổi 6 có nối câu hỏi với câu trả lời.</li>'
        '<li><b>Look and write</b> (buổi 3, 4, 5): tô chữ mờ, rồi tự viết lại cho từ đã học. Buổi 5 có <b>Listen and write a number (Nghe P2)</b>.</li>'
        '<li>Mỗi bài có 1 câu mẫu (nhãn <i>example</i>). Hình dạng và lời dặn giống đề thi để con quen đề.</li></ul>'
        '<h3>Trang Trung (1 trang mỗi buổi, không đổi)</h3><ul>'
        '<li>描红 trong ô 田字格: mỗi chữ có một dòng hiện từng nét (ô thứ k có k nét đầu, nét mới viết tô đỏ, các nét trước màu đen), rồi ô mẫu cả chữ, 2 ô xám để tô theo, 3 ô trống, 连一连, 看图选一选, 写数字, 说一说; buổi 5 có 听一听 ✓ ✗ (YCT2 Nghe P1); buổi 6 có 看图 听 说 (YCT 口试 P1).</li>'
        '<li>Cuối unit: <b>Check-up 1</b> (8 mục, đôi bạn chấm chéo 0–2, tổng /16, sao) và trang đáp án cho bạn chấm.</li>'
        '<li>Chữ Hán tập viết ở Unit 1: 星 期 天 月 年 日 点 钟 几 今 在; số viết ở bài 写一写 (buổi 3–5) và Check-up: 一 二 三 四 五 六 七 十. Mọi chỗ viết chữ Hán đều dùng cùng một kiểu hiện nét: dòng từng nét (ô thứ k có k nét đầu, nét mới tô đỏ) ở bài 描一描，写一写, dải "How to write" ở bài 写一写 buổi 3–5 (cho đúng các số trong đề, không lộ đáp án từng câu), và dòng từng nét cạnh đáp án 三 七 六 ở trang đáp án đôi bạn để bạn chấm (đề Check-up không có dải này để không lộ đáp án). Thứ tự nét lấy từ dữ liệu hanzi-writer-data (giấy phép Arphic Public License, chép kèm trong cong-cu/workbook/hanzi/).</li></ul>'
        '</div>')
    return page(body, 'Hướng dẫn cô', 'Workbook Canopy · Unit 1 · bản mẫu', 'Cô', foot='Bản của cô – không phát cho con', name=False)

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
    body = '<div class="vi"><h2>Đáp án tiếng Anh · Buổi 5 và 6</h2>' + _en_tables((5, 6)) + '</div>'
    return page(body, 'Đáp án Anh', 'Buổi 5–6', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_ans_zh():
    body = (
        '<div class="vi"><h2>Đáp án tiếng Trung · 4 buổi và Check-up</h2>'
        '<h3>Buổi 3 · Trang Trung</h3>'
        + t([['2 连一连', 'Monday→星期一 · Wednesday→星期三 · Friday→星期五 · Saturday→星期六'], ['3 选一选', '1 A 今天星期二 · 2 B 今天星期四 · 3 B 今天星期天'],
             ['4 写一写', '二 · 四 · 五 · 六 (Tuesday, Thursday, Friday, Saturday)'], ['5 说一说', '今天星期几？ 今天星期…']])
        + '<h3>Buổi 4 · Trang Trung</h3>'
        + t([['2 连一连', 'tranh tháng 1→一月 · tháng 6→六月 · tháng 10→十月'], ['3 选一选', '1 A 现在是十二月 · 2 B 现在是三月 · 3 A 现在是六月'],
             ['4 写一写', '一 · 三 · 六 · 十'], ['5 说一说', '现在是几月？ 我的生日是…月']])
        + '<h3>Buổi 5 · Trang Trung</h3>'
        + t([['2 连一连', '七点 · 十二点 · 两点 theo tranh đồng hồ'],
             ['3 Nghe (QR u1-b5-yct)', 'ví dụ ✓ 七点 · 1 ✓ 十二点 · 2 ✗ 一点钟 (tranh 2 giờ) · 3 ✗ 两点 (tranh 7 giờ) · 4 ✓ 一点钟 · 5 ✗ 星期三 (tranh Tuesday)'],
             ['4 写一写', '七 · 十二 · 一']])
        + '<h3>Buổi 6 · Trang Trung</h3>'
        + t([['2 连一连', '今天星期几？→今天星期一。 · 现在是几月？→现在是十月。 · 现在几点？→现在七点。 · 今天星期一吗？→对！'],
             ['3 ✓ ✗', '例 ✓ · 1 ✓ 今天星期五 · 2 ✗ 现在七点 (tranh 2 giờ) · 3 ✓ 现在是十二月 · 4 ✗ 你看钟 (tranh nhìn lịch)'],
             ['4 听说 (QR u1-b6-noi)', 'nghe rồi nói theo: 今天星期六 · 现在两点 · 你看日历 · 我的生日是六月']])
        + '<h3>Check-up 1 · đáp án (cũng in ở trang "Partner key" cho bạn chấm)</h3>'
        + t([['Mục 1', 'Saturday'], ['Mục 2', 'October'], ['Mục 3', "It's two o'clock."], ['Mục 4', "It's Friday."], ['Mục 5', '三'], ['Mục 6', '七'], ['Mục 7', '六'], ['Mục 8', '读 现在是十月。 Xiànzài shì shíyuè.']])
        + '</div>')
    return page(body, 'Đáp án Trung', 'Buổi 3–6 và Check-up', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_script():
    qrs = QRS()
    body = (
        '<div class="vi"><h2>Mã QR và lời nghe của các track bài thi</h2>'
        '<h3>Mã QR → trang nghe (dùng lại giọng đã có, không tốn khoá)</h3>'
        + f'<table><tr><th>Mã</th><th>Nội dung</th></tr>{qrs}</table>'
        '<div class="note">Địa chỉ nghe: ' + E(qr_url('<mã>')) + '. Track ghép từ giọng đã duyệt của web Canopy (Anh: Despina, Trung: giọng đã nghe kiểm). Trang nghe nằm ở thư mục nghe/ của kho canopy và chỉ chạy khi web đã đẩy lên Pages.</div>'
        '<h3>u1-b5-nghe · Starters Nghe phần 2 (mỗi câu phát 2 lần, trả lời bằng số)</h3>'
        + t([['Ví dụ', "It's seven o'clock. → 7"], ['1', "It's two o'clock now. → 2"], ['2', "At twelve o'clock, we have some cake. → 12"],
             ['3', "It's not two o'clock. It's one o'clock. → 1"], ['4', 'How many months? Twelve months! → 12'], ['5', "Seven o'clock? Oh no! Five minutes, Bông! Time for school! → 5 (số 7 là mồi nhiễu)"]])
        + '<h3>u1-b5-yct · YCT 2 Nghe phần 1</h3>'
        + t([['Ví dụ', '七点 ✓'], ['1', '十二点'], ['2', '一点钟'], ['3', '两点'], ['4', '一点钟'], ['5', '星期三']])
        + '<h3>u1-b6-noi · 口试 phần 1</h3>' + t([['1–4', '今天星期六。 现在两点。 你看日历。 我的生日是六月。 (mỗi câu: nghe, nghỉ 4 giây để con nói theo, nghe lại)']])
        + '<h3>u1-check</h3>' + t([['1', 'Saturday (2 lần)'], ['2', 'October (2 lần)']])
        + '</div>')
    return page(body, 'Mã QR và lời nghe', 'Workbook Canopy · Unit 1', 'Cô', foot='Bản của cô – không phát cho con', name=False)

if __name__ == '__main__':
    open(os.path.join(OUT, 'wb_u1_co.html'), 'w', encoding='utf-8').write(doc(p_guide() + p_ans1() + p_ans1b() + p_ans_zh() + p_script(), 'Canopy Workbook Unit 1 – ban cua co'))
    print('đã ghi out/wb_u1_co.html')
