"""Bản của cô (tiếng Việt): hướng dẫn, đáp án, lời nghe. Không phát cho con.  python3 wb_u1_co.py → out/wb_u1_co.html"""
import os
from wb_lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')

def t(rows, head=None):
    h = ''.join(f'<th>{c}</th>' for c in head) if head else ''
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table>{("<tr>" + h + "</tr>") if head else ""}{b}</table>'

def p_guide():
    qrs = ''.join(f'<tr><td class="key">{c}</td><td>{d}</td><td>{E(qr_url(c))}</td></tr>' for c, d in [
        ('u1-tu', 'Nghe ngấm cả unit: Anh rồi Trung (trang mở unit)'), ('u1-b3-tu', 'Buổi 3: thứ trong tuần'), ('u1-b4-tu', 'Buổi 4: tháng, lịch'),
        ('u1-b5-tu', 'Buổi 5: giờ chẵn'), ('u1-b6-tu', 'Buổi 6: hỏi – đáp ôn unit'), ('u1-b5-nghe', 'Starters · Nghe phần 2 (nghe, viết số)'),
        ('u1-b5-yct', 'YCT 2 · Nghe phần 1 (đúng ✓ sai ✗)'), ('u1-b6-noi', 'YCT 口试 phần 1 (nghe, nói theo)'), ('u1-check', 'Check-up 1: chính tả đôi bạn')])
    body = (
        '<div class="vi"><h2>Workbook Canopy · Unit 1 · BẢN MẪU cho cô duyệt</h2>'
        '<div class="note">Bản của cô, không phát cho con. Trang của con không có chữ tiếng Việt: lời dặn bằng tiếng Anh (trang Anh) và tiếng Trung kèm pinyin (trang Trung).</div>'
        '<h3>Khuôn mỗi buổi: 3 trang A4 (trang truyện tranh, trang Anh, trang Trung)</h3>'
        + t([['3', 'Ngày 5–6', 'Thứ trong tuần: Monday–Sunday, weekend, beach, pool', '星期 · 星 期 天'],
             ['4', 'Ngày 7–8', 'Tháng, lịch: January, March, June, October, December, month, year, calendar', '月 · 月 年 日'],
             ['5', 'Ngày 9–10', 'Giờ chẵn: seven / twelve / one / two o\'clock, what time · luyện đề Starters Nghe 2, YCT2 Nghe 1', '点 · 点 钟'],
             ['6', 'Ngày 11–12', 'Ôn unit: ngày – tháng – giờ · luyện đề Starters Đọc–Viết 3 và 2, YCT 口试 1', '复习 · 几 今 在']],
            ['Buổi', 'Ngày web', 'Nội dung (từ web Canopy)', 'Trang Trung · chữ tập viết'])
        + '<h3>Dạng bài đã dùng (bám đề Starters / YCT)</h3><ul>'
        '<li><b>Look and write:</b> tô theo chữ mờ rồi tự viết trên dòng 4 đường (buổi 3, 4, 5).</li>'
        '<li><b>Look at the letters (Starters Đọc–Viết P3):</b> xếp chữ cái rồi viết từ; có 1 câu mẫu (buổi 3, 4, 6).</li>'
        '<li><b>Look and read, tick ✓ ✗ (Đọc–Viết P1)</b> buổi 3, 4 · <b>yes / no (Đọc–Viết P2)</b> buổi 5, 6 · <b>Điền từ trong khung (Đọc–Viết P4)</b> buổi 3, 4.</li>'
        '<li><b>Listen and write a number (Nghe P2):</b> buổi 5, đáp án chỉ là số (đúng luật đề Starters).</li>'
        '<li>Trang Trung: 描红 trong ô 田字格 có số thứ tự nét, 连一连, 看图选一选, 写数字, 说一说; buổi 5 có 听一听 ✓ ✗ (YCT2 Nghe P1); buổi 6 có 看图 听 说 (YCT 口试 P1).</li>'
        '<li><b>Story time (trang truyện tranh, đầu mỗi buổi):</b> 4 tranh cảnh có câu Anh, câu Trung và pinyin lấy đúng từ truyện trên web (ngày 5–6, 7–8, 9–10, 11–12). Cho con chỉ tranh, đọc theo cô, rồi kể lại cho bạn nghe. ''Trong lời Trung, bạn trai là <b>Leo</b> (khớp lời Anh); web sẽ được đổi theo (cô đã chọn tên Leo ngày 18/12).</li>'
        '<li>Cuối unit: <b>Check-up 1</b> (8 mục, đôi bạn chấm chéo 0–2, tổng /16, sao) + trang đáp án cho bạn chấm.</li></ul>'
        '<h3>Mã QR → trang nghe (dùng lại giọng đã có, không tốn khoá)</h3>'
        + f'<table><tr><th>Mã</th><th>Nội dung</th><th>Địa chỉ</th></tr>{qrs}</table>'
        '<div class="note">Các track ghép từ giọng đã duyệt của web Canopy (Anh: Despina, Trung: giọng đã nghe kiểm). Câu đề nghe phát 2 lần, tiếng "ding" báo số câu. '
        'Trang nghe nằm ở thư mục nghe/ của kho canopy và chỉ chạy khi web đã đẩy lên Pages.</div></div>')
    return page(body, 'Hướng dẫn cô', 'Workbook Canopy · Unit 1 · bản mẫu', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_ans1():
    body = (
        '<div class="vi"><h2>Đáp án · Buổi 3 và 4</h2>'
        '<h3>Buổi 3 · Trang Anh</h3>'
        + t([['1 Look and write', 'Monday · Wednesday · Friday · Sunday (viết lại từ mờ)'], ['2 Letters', 'ví dụ pool · 1 beach · 2 shell · 3 weekend'],
             ['3 Tick/cross', 'ví dụ ✓ (Tuesday) · 1 ✓ beach · 2 ✗ (tranh bể bơi, câu nói shell) · 3 ✓ weekend'],
             ['4 Điền từ', '1 weekend · 2 beach · 3 shells · 4 Sunday · 5 pool (Monday là từ thừa)'], ['5 Viết về em', 'câu trả lời mở: today is… / my favourite day is…']])
        + '<h3>Buổi 3 · Trang Trung</h3>'
        + t([['2 连一连', 'Monday→星期一 · Wednesday→星期三 · Friday→星期五 · Saturday→星期六'], ['3 选一选', '1 A 今天星期二 · 2 B 今天星期四 · 3 B 今天星期天'],
             ['4 写一写', '二 · 四 · 五 · 六 (Tuesday, Thursday, Friday, Saturday)'], ['5 说一说', '今天星期几？ 今天星期…']])
        + '<h3>Buổi 4 · Trang Anh</h3>'
        + t([['1 Look and write', 'January · March · June · October'], ['2 Letters', 'ví dụ clock · 1 calendar · 2 month · 3 year'],
             ['3 Tick/cross', 'ví dụ ✓ (June) · 1 ✓ clock · 2 ✗ (tranh lịch, câu nói clock) · 3 ✗ (tranh tháng 10, câu nói March)'],
             ['4 Điền từ', '1 calendar · 2 month · 3 October · 4 year · 5 twelve (clock là từ thừa)'], ['5 Viết về em', 'My birthday is in… (mở)']])
        + '<h3>Buổi 4 · Trang Trung</h3>'
        + t([['2 连一连', 'tranh tháng 1→一月 · tháng 6→六月 · tháng 10→十月'], ['3 选一选', '1 A 现在是十二月 · 2 B 现在是三月 · 3 A 现在是六月'],
             ['4 写一写', '一 · 三 · 六 · 十'], ['5 说一说', '现在是几月？ 我的生日是…月']]) + '</div>')
    return page(body, 'Đáp án', 'Buổi 3–4', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_ans2():
    body = (
        '<div class="vi"><h2>Đáp án · Buổi 5, 6 và Check-up</h2>'
        '<h3>Buổi 5 · Trang Anh</h3>'
        + t([['1 Look and write', "seven o'clock · twelve o'clock · one o'clock · two o'clock"],
             ['2 Nghe, viết số (QR u1-b5-nghe)', 'ví dụ 7 · 1 → 2 · 2 → 12 · 3 → 1 · 4 → 12 · 5 → 5'],
             ['3 yes/no', 'ví dụ yes (12) · 1 yes (7) · 2 no (tranh 2 giờ, câu nói one) · 3 yes (1 giờ)'],
             ['4 Vẽ kim đồng hồ', 'kim ngắn chỉ 7, 1, 2; kim dài chỉ 12']])
        + '<h3>Buổi 5 · Trang Trung</h3>'
        + t([['2 连一连', '七点 · 十二点 · 两点 theo tranh đồng hồ'],
             ['3 Nghe (QR u1-b5-yct)', 'ví dụ ✓ 七点 · 1 ✓ 十二点 · 2 ✗ 一点钟 (tranh 2 giờ) · 3 ✗ 两点 (tranh 7 giờ) · 4 ✓ 一点钟 · 5 ✗ 星期三 (tranh Tuesday)'],
             ['4 写一写', '七 · 十二 · 一']])
        + '<h3>Buổi 6 · Trang Anh</h3>'
        + t([['1 Letters', 'ví dụ year · 1 weekend · 2 calendar · 3 minutes'],
             ['2 yes/no', 'ví dụ yes · 1 yes (7 giờ) · 2 no (tranh 2 giờ, câu one) · 3 yes (June) · 4 no (cậu bé nhìn lịch, câu nói clock) · 5 yes (Friday)'],
             ['3 Match', "What day is it today?→It's Monday. · What month is it?→It's October. · What time is it?→It's seven o'clock. · How many months?→Twelve months!"],
             ['4 Viết về em', 'mở']])
        + '<h3>Buổi 6 · Trang Trung</h3>'
        + t([['2 连一连', '今天星期几？→今天星期一。 · 现在是几月？→现在是十月。 · 现在几点？→现在七点。 · 今天星期一吗？→对！'],
             ['3 ✓ ✗', '例 ✓ · 1 ✓ 今天星期五 · 2 ✗ 现在七点 (tranh 2 giờ) · 3 ✓ 现在是十二月 · 4 ✗ 你看钟 (tranh nhìn lịch)'],
             ['4 听说 (QR u1-b6-noi)', 'nghe rồi nói theo: 今天星期六 · 现在两点 · 你看日历 · 我的生日是六月']])
        + '<h3>Check-up 1 · đáp án (cũng in ở trang "Partner key" cho bạn chấm)</h3>'
        + t([['Mục 1', 'Saturday'], ['Mục 2', 'October'], ['Mục 3', "It's two o'clock."], ['Mục 4', "It's Friday."], ['Mục 5', '三'], ['Mục 6', '七'], ['Mục 7', '六'], ['Mục 8', '读 现在是十月。 Xiànzài shì shíyuè.']])
        + '</div>')
    return page(body, 'Đáp án', 'Buổi 5–6 và Check-up', 'Cô', foot='Bản của cô – không phát cho con', name=False)

def p_script():
    body = (
        '<div class="vi"><h2>Lời nghe của các track bài thi</h2>'
        '<h3>u1-b5-nghe · Starters Nghe phần 2 (mỗi câu phát 2 lần, trả lời bằng số)</h3>'
        + t([['Ví dụ', "It's seven o'clock. → 7"], ['1', "It's two o'clock now. → 2"], ['2', "At twelve o'clock, we have some cake. → 12"],
             ['3', "It's not two o'clock. It's one o'clock. → 1"], ['4', 'How many months? Twelve months! → 12'], ['5', "Five minutes, Bông! At twelve o'clock, we have some cake. → 5 (số 12 là mồi nhiễu)"]])
        + '<h3>u1-b5-yct · YCT 2 Nghe phần 1</h3>'
        + t([['Ví dụ', '七点 ✓'], ['1', '十二点'], ['2', '一点钟'], ['3', '两点'], ['4', '一点钟'], ['5', '星期三']])
        + '<h3>u1-b6-noi · 口试 phần 1</h3>' + t([['1–4', '今天星期六。 现在两点。 你看日历。 我的生日是六月。 (mỗi câu: nghe, nghỉ 4 giây để con nói theo, nghe lại)']])
        + '<h3>u1-check</h3>' + t([['1', 'Saturday (2 lần)'], ['2', 'October (2 lần)']])
        + '<h3>Chữ Hán tập viết: nguồn dữ liệu nét</h3>'
        '<div class="note">Thứ tự nét và số nét lấy từ dữ liệu hanzi-writer-data (giấy phép Arphic Public License, chép kèm trong cong-cu/workbook/hanzi/). '
        'Chữ tập viết ở Unit 1: 星 期 天 月 年 日 点 钟 几 今 在.</div></div>')
    return page(body, 'Lời nghe và nguồn', 'Workbook Canopy · Unit 1', 'Cô', foot='Bản của cô – không phát cho con', name=False)

if __name__ == '__main__':
    open(os.path.join(OUT, 'wb_u1_co.html'), 'w', encoding='utf-8').write(doc(p_guide() + p_ans1() + p_ans2() + p_script(), 'Canopy Workbook Unit 1 – ban cua co'))
    print('đã ghi out/wb_u1_co.html')
