# Web dạy trên lớp online · Canopy 60 buổi

Link: `day-online/` (danh sách buổi), `day-online/?b=3` (mở thẳng buổi 3). Đủ 60 buổi: buổi 3–6 soạn tay trong `bai/`; các buổi còn lại sinh từ bản soạn gọn (xem “Soạn nhanh”).

## Nguyên tắc
1. **Con đã học 2 ngày web trước buổi**, nên trên lớp không giảng lại web: con dùng tiếng với cô và với bạn.
2. **Màn chỉ là nền.** Không tự đọc, không tự chạy, không tự chấm. Loa chỉ kêu khi cô bấm. Cô nói trước, máy làm mẫu khi cần.
3. **Dễ như bấm slide** (điểm hay của bài giảng Lingo Cub): một phím → cho cả buổi, mỗi trang một việc, routine cố định theo cùng thứ tự ở mọi buổi.
4. **Cả lớp trả lời cùng lúc**: giơ ngón tay, viết giơ giấy, gõ chat rồi gửi cùng lúc, đứng – ngồi, tìm đồ vật. Nhãn vàng góc phải nói cho con biết trả lời bằng cách nào. Con không cần máy thứ hai, không cần link.
5. **Khoảng trống thông tin thật**: bí mật viết ra giấy, tuần thật, tháng sinh thật, giờ thật, nên bạn phải hỏi mới biết.
6. **Sân của cô** mỗi buổi: ba ô ảnh để cô thay bằng ảnh thật, kể chuyện của mình, 2–3 cách gợi ý hoặc cách của cô.
7. Chỉ thi theo đội, không xếp hạng từng con. Mỗi con có 5 đèn đếm lượt nói; viền vàng là con ít nói nhất.

## Routine cố định, 60 phút (chị Duyên, 25/12/2026)
| Phần trên màn | Việc | Phút |
|---|---|---|
| Sing 唱一唱 | hỏi ngày thật, hát, xem video có việc nghe | 7 |
| Words 词语 | thẻ từ đủ theo khung (từ mới + từ ôn), rồi 1–2 trò | 8 |
| Sentences 句子 | mẫu câu có ô thay từ, so hai tiếng | 7 |
| Practice 练习 | bài tập: chọn, xếp câu, vận động, viết chữ | 8 |
| Talk 说一说 | sân của cô, rồi con nói với bạn | 8 |
| Team 比一比 | hai đội thi, cả hai đội cùng làm mọi câu | 6 |
| Read 读书 | đọc truyện: đoán, Anh, Trung, 5 câu hỏi hiểu truyện (buổi 6 thêm diễn vai) | 8 |
| Translate 翻译 | phiên dịch nhí hai chiều, câu cuối là thử thách | 5 |
| Bye 再见 | mỗi con nói một câu, khen | 3 |

Bài hát, câu mẫu, câu chuyển ngữ lấy từ khung `canopy-a.json`. Trang `du:1` là trang dự phòng, mặc định ẩn, cô bật ở phím O.

## Thẻ từ, câu hỏi truyện, âm thanh (chị Duyên, 26/12/2026)
- **Mỗi buổi phải có đủ từ của khung** (cột lop.flash) ở trang `tv`: nhóm từ mới đi từng thẻ, nhóm `on:1` là từ ôn dùng trong bài, chỉ hiện cả bảng. Từ chức năng (which, now, at…) phải có câu mẫu `vd`. Cô ẩn từ bằng nút “Chọn từ”, máy nhớ theo buổi.
- **Mỗi truyện 5 câu hỏi** ở trang `hieu`: xen câu hỏi Anh và Trung, `c` là số thứ tự câu chứng cứ trong truyện. Không bắt con nhớ: có nút “Look back”. Trả lời xong mới hiện tranh.
- **Truyện của buổi** lấy từ reader trên web học (chị Duyên chọn 27/12/2026): đủ tranh, đủ giọng hai tiếng; con đã nghe ở nhà nên trên lớp con đọc cùng cô. Buổi 3 The Weekend, 4 Twelve Months, 5 Tick-Tock, 6 What Day Is It? (Bông và mẹ).
- **Giọng: không thu mới trước khi tìm hết kho cũ.** `cong-cu/day-online/giong-them.json` ghi giọng lấy lại từ kho khác hoặc cắt từ câu dài (có nguồn và giây cắt), tệp ở `tai-nguyen/cp/giong-day/`. Không dùng giọng cô Hươu cho Canopy. Khi soạn câu mẫu, ưu tiên câu đã có giọng trên web học. Câu hỏi, lời dặn thì cô nói, không cần loa.
- **Âm thanh**: loa bấm lần nữa là dừng, bấm tiếp hoặc sang trang là im. Thanh dưới có tắt mở mọi tiếng (M), to nhỏ, đọc chậm (S); Bảng của cô cũng tắt mở được. Mở lại buổi thì tiếng luôn bật.
- Kiểm: `node cong-cu/day-online/thu-tieng.js`.

## Bài hát tự dựng (chị Duyên, 25/12/2026)
Khuôn: gọi từ vựng (Anh 1 lần, Trung 2 lần) → hát tiếng Anh 2 lượt → hát tiếng Trung 2 lượt, **cùng một giai điệu và nền nhạc**. Không lấy nhạc của video YouTube (của người khác): dùng giai điệu dân gian hết bản quyền, nhạc nền tự tạo, lời của chương trình (cột baihat trong khung). Mẫu: `u1-seven-days` (giai điệu Oh My Darling, Clementine). Giọng hát: máy hát SoulX-Singer (mã nguồn mở Apache 2.0, chạy tại chỗ, 0 đồng) hát đúng nốt và lời; không dùng giọng đọc kéo dài nữa vì bị méo.
Thêm bài: 1) viết `cong-cu/bai-hat/bai_<mã>.py` (lời, âm, nốt); 2) `hat_may.py` hát và tự chấm nốt, lời, giữ lượt ít lỗi nhất (có bắt cả âm tiết thừa sau chữ cuối câu, vd "Monday" + "cây"); 3) `hat.py` ghép nhạc và chữ chạy. Có người thật thu thì thay tệp trong `cong-cu/bai-hat/giong/` rồi chạy lại bước 3.

## Phim hoạt hình cho bài hát (chị Duyên, 25/12/2026)
Bài có `day-online/phim/<mã>.js` thì trang hát chiếu phim hoạt hình thay cho màn chữ; bài chưa có phim vẫn dùng màn chữ cũ. `phim.js` là máy dựng (nhân vật chớp mắt, hát khớp lời, uốn người, khói, pháo giấy, lời chạy chữ, cờ bảy ngày); mỗi phim chỉ viết cảnh theo mốc của `bai-hat.js`.
Yêu cầu của chị: hình minh hoạ ĐÚNG nội dung lời hát, dùng nhân vật và tranh có sẵn, mỗi lượt hát một câu chuyện nhỏ có yếu tố bất ngờ hoặc gây cười, không lặp cảnh.
Tốc độ cho trẻ (chị Duyên chốt 25/12/2026, bản nhịp 100 bị nhanh quá): hát nhịp 72 (khoảng 0,42 giây một tiếng ngắn), từ đọc chậm 0,86 và câu dài 0,78 so với giọng gốc, sau mỗi lượt đọc nghỉ ít nhất 0,9 giây để con nhắc lại; câu dài thì từng từ sáng lên theo lời đọc; tiếng động rơi đúng lúc hát phải nhỏ. Muốn đổi nhanh chậm thì sửa `bpm` trong bai_*.py rồi cho máy HÁT LẠI, không kéo giãn giọng; hình tự khớp theo.
Chuyển động cho trẻ (chị Duyên góp ý 26/12/2026): không lia máy nhanh rồi khựng, không rung cả khung hình lúc đang hát. Cảnh nền đứng yên, nhân vật chạy qua thật đều; muốn nhấn từ nào thì cho vật của từ đó to lên nhẹ.
Làm bài mới: 1) hat.py; 2) viết `phim/<mã>.js` và danh sách tiếng động `tieng`; 3) `tieng.py <mã>` trộn tiếng động tự tạo; 4) `quay.js <mã> thu - 320x180` vẽ thử mọi khung (phải 0 lỗi, thử cả 368x160 và 240x180); 5) `quay.js <mã> phim <tệp.mp4>` nếu cần tệp video. Hình diễn viên đã tách nền ở `tai-nguyen/cp/phim/`.

## Phím
→ hoặc cách: tiếp · ← lùi · R gọi con ít nói nhất · T đếm giờ · D bút · B bảng trắng · F “Look at me!” · N gợi ý cho cô · O toàn buổi (bỏ trang, thêm trang của cô) · P ẩn/hiện pinyin · M tắt/mở tiếng · S đọc chậm · Z hoàn tác lượt nói. Bấm tên con = +1 lượt, giữ Shift = bớt.
**Bảng của cô**: nút hai cửa sổ ở thanh dưới, mở cửa sổ riêng có lời gợi ý, giờ, trang sau; chỉ chia sẻ cửa sổ chính lên Zoom.

## Dữ liệu
Tất cả lưu trong trình duyệt máy cô (`cday-…`): tên con, vị trí trang, ảnh và trang cô thêm. Chưa gửi sao về máy chủ.

## Soạn nhanh (28/12/2026)
- Bản soạn từng buổi: `cong-cu/day-online/soan/uNN.py` (mỗi buổi một lệnh `B(...)`: câu hỏi, câu mẫu, bẫy, vận động, trò nói, 5 câu hỏi truyện). Nghĩa, tranh, câu mẫu cho từ khó vẽ, bài hát thêm, bìa: `soan/tu_bo_sung.py`. SỬA Ở ĐÂY, đừng sửa `bai/bNN.js` của buổi 1–2, 7–60.
- Dựng lại: `node cong-cu/day-online/bo_do.js khung60.json bodo.json` (gom từ, truyện, video của web 120 ngày) → `python3 cong-cu/day-online/soan.py bodo.json [số buổi]` → `dung.py` → `thu.js`. `soan.py` tự báo buổi lệch 60 phút, thiếu 5 câu hỏi, thiếu tranh, thiếu tiếng Trung; mọi từ của khung chưa có thẻ thì tự thêm vào cuối trang từ vựng.
- **Tranh truyện (28/12/2026): vẽ thật cho cả 120 truyện**, web học và web dạy dùng chung (`tai-nguyen/canh/tr`, bản nét 1.000 px ở `cong-cu/tranh-truyen/goc`). Tranh ghép `gh` chỉ còn là phương án dự phòng khi thêm truyện mới. Tranh vị trí (gấu trong hộp, mèo trên cây…): `ghep_tranh.py`.
- `thu.js`: `BUOI=7,8` chọn buổi, `NHANH=1` không đợi nét chữ, `LOAI=tv,story` chỉ chụp loại trang đó.
- Chữ dài quá khung thì `vua()` trong `day.js` tự thu nhỏ.

## Thêm buổi
- Soạn `bai/bNN.js` (xem `b03.js`; loại trang ở `man.js`), thêm `<script>` vào `index.html`, đổi `?v=`.
- `python3 -W ignore cong-cu/day-online/dung.py -v`: sinh pinyin theo từ điển, dò giọng có sẵn, nét chữ. Không gọi API.
- `node cong-cu/day-online/thu.js [thư mục ảnh]`: máy bấm hết các buổi, báo lỗi JS, file thiếu, chữ tràn (thêm số buổi vào danh sách trong tệp).
- Bản offline 48 buổi: rút sau, giữ nguyên khuôn trang.
