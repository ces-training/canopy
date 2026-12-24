# Web dạy trên lớp online · Canopy 60 buổi

Link: `day-online/` (danh sách buổi), `day-online/?b=3` (mở thẳng buổi 3). Đã có buổi 3–6 (Unit 1), mẫu chờ chị Duyên duyệt trước khi làm tiếp.

## Nguyên tắc
1. **Con đã học 2 ngày web trước buổi**, nên trên lớp không giảng lại web: con dùng tiếng với cô và với bạn.
2. **Màn chỉ là nền.** Không tự đọc, không tự chạy, không tự chấm. Loa chỉ kêu khi cô bấm. Cô nói trước, máy làm mẫu khi cần.
3. **Dễ như bấm slide** (điểm hay của bài giảng Lingo Cub): một phím → cho cả buổi, mỗi trang một việc, tám phần cố định theo cùng thứ tự ở mọi buổi.
4. **Cả lớp trả lời cùng lúc**: giơ ngón tay, viết giơ giấy, gõ chat rồi gửi cùng lúc, đứng – ngồi, tìm đồ vật. Nhãn vàng góc phải nói cho con biết trả lời bằng cách nào. Con không cần máy thứ hai, không cần link.
5. **Khoảng trống thông tin thật**: bí mật viết ra giấy, tuần thật, tháng sinh thật, giờ thật, nên bạn phải hỏi mới biết.
6. **Sân của cô** mỗi buổi: ba ô ảnh để cô thay bằng ảnh thật, kể chuyện của mình, 2–3 cách gợi ý hoặc cách của cô.
7. Không xếp hạng. Mỗi con có 5 đèn đếm lượt nói; viền vàng là con ít nói nhất.

## Khung 60 phút
Hello 6 · Warm up 7 · Discover 9 · Play 10 · Story 11 · Write 6 · My turn 8 · Goodbye 3 (buổi 6 diễn kịch nên Story 14, Discover 5).

## Phím
→ hoặc cách: tiếp · ← lùi · R gọi con ít nói nhất · T đếm giờ · D bút · B bảng trắng · F “Look at me!” · N gợi ý cho cô · O toàn buổi (bỏ trang, thêm trang của cô) · P ẩn/hiện pinyin · Z hoàn tác lượt nói. Bấm tên con = +1 lượt, giữ Shift = bớt.
**Bảng của cô**: nút hai cửa sổ ở thanh dưới, mở cửa sổ riêng có lời gợi ý, giờ, trang sau; chỉ chia sẻ cửa sổ chính lên Zoom.

## Dữ liệu
Tất cả lưu trong trình duyệt máy cô (`cday-…`): tên con, vị trí trang, ảnh và trang cô thêm. Chưa gửi sao về máy chủ.

## Thêm buổi
- Soạn `bai/bNN.js` (xem `b03.js`; loại trang ở `man.js`), thêm `<script>` vào `index.html`, đổi `?v=`.
- `python3 -W ignore cong-cu/day-online/dung.py -v`: sinh pinyin theo từ điển, dò giọng có sẵn, nét chữ. Không gọi API.
- `node cong-cu/day-online/thu.js [thư mục ảnh]`: máy bấm hết các buổi, báo lỗi JS, file thiếu, chữ tràn (thêm số buổi vào danh sách trong tệp).
- Bản offline 48 buổi: rút sau, giữ nguyên khuôn trang.
