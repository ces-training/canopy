# Canopy · Anh – Trung – Kids · web 120 ngày

Link (sau khi bật GitHub Pages cho kho): https://ces-training.github.io/canopy/

Web tự học khoá Canopy (khoá 4/9), dựng theo khuôn web Seedling (kho `hoc.mot.lan.duoc.hai.ngon.ngu`, thư mục `seedling/`),
giữ bố cục, các dạng bài, Hộp ôn, nghỉ mắt, Phép thuật lời nói, Phòng đổi quà.

## Khác Seedling
- **Thầy Nam** (Mr Nam · Nam老师) thay cô Hươu ở mọi chỗ. Lời khen, đúng, sai, nhắc, xong: tiếng Anh rồi tiếng Trung (`canopy-thay.js`).
  Tiếng Việt chỉ ở chỗ khó: lần đầu gặp một dạng bài, dạng đề; bước Cầu nối mỗi ngày.
- **Bước mới “Cầu nối Anh – Trung”** (`cn`): một cặp câu Anh – Trung, chỗ giống, chỗ khác, lời thầy Nam.
- **Không có vè** (thay bằng bài hát, ở dải Xem thêm), chưa có big book (đợt 2).
- **Máy chủ riêng cho Canopy 60 buổi** (chị chốt 14/12 tối): Google Sheet + Apps Script riêng (`apps-script/Code.gs`, link /exec ở `cong-cu/may_chu.txt`,
  `dong_goi.py` gắn vào `seedling-may-chu.js`). Mã con, PIN, Bảng của cô, tiến độ, ví sao, thú cưng tính riêng từ đầu, không dùng chung với lớp offline 48 buổi.
  Tiến độ Canopy lưu trên máy ở khoá `cnp-progress`, dòng `MÃ.cp` trên máy chủ.
  Web nằm ở tên miền `ces-training.github.io`, khác tên miền Seedling, nên đoạn "mang sao sang từ Seedling" trong `canopy-noi.js` / `canopy-sau.js`
  không tìm thấy dữ liệu để mang (không có gì được chép sang); con bắt đầu từ 0 sao.

## Trang quản trị lớp của cô
`quan-tri-lop/` (https://ces-training.github.io/canopy/quan-tri-lop/): điểm danh 60 buổi, tiến độ web, ghi chú, tài khoản + PIN + thẻ QR của các con, thưởng sao, duyệt quà, tài nguyên. Nối vào máy chủ Canopy ở trên (mã lớp `sd`). Xem `quan-tri-lop/README.md`.

## Bản đồ
Mở khoá (ngày 1–4) · Chặng 1: Unit 1–4 (5–36) + Ôn chặng 1 (37–40) · Chặng 2: Unit 5–8 (41–72) + Ôn chặng 2 (73–76) ·
Chặng 3: Unit 9–12 (77–108) · Cuối khoá (109–112) · Lễ hội (113–120, nghe hiểu).

## Sinh lại dữ liệu (đừng sửa tay `canopy-data.js`, `xem-them-data.js`)
```
python3 cong-cu/build_canopy.py <kho hoc.mot.lan.duoc.hai.ngon.ngu, nhánh canopy-khung-1412>
python3 cong-cu/dong_goi.py     <kho hoc.mot.lan.duoc.hai.ngon.ngu>
python3 cong-cu/kiem-tra-choi-het.py 8      # máy tự chơi hết 120 ngày
```
- Nội dung lấy từ khung `chuong-trinh/cong-cu/khung/grid/out/canopy-a/b/c.json`. Câu Anh – Trung chỉ ghép khi khớp nghĩa hai chiều
  (từ điển rút từ khung + thẻ cũ); câu không khớp chắc chắn thì không đưa vào Phiên dịch nhí.
- Pinyin luôn sinh bằng `pinyin_chuan.py` (CC-CEDICT).
- Tranh, giọng: dùng lại của Seedling / Little Seed khi trùng chữ; mục mới lấy từ lô Canopy đợt 1 (`tai-nguyen/cp/tu/`, `tai-nguyen/cp/giong/`)
  khi đã có file; chưa có thì thẻ hiện biểu tượng và giọng Anh – Trung tạm là giọng máy. Danh sách còn thiếu: `cong-cu/con_thieu.json`.
